#!/usr/bin/env bash
# Usage: bash launch_f3_local.sh /path/to/repo /new/empty/workspace
set -euo pipefail
repo="$(cd "$1" && pwd)"
mkdir -p "$2"
workspace="$(cd "$2" && pwd)"
if [ -n "$(ls -A "$workspace")" ]; then echo "Workspace must be empty" >&2; exit 2; fi
stable=b4727bf9f200ee58c7b0920f9f153ef4ae05127d
candidate=09420373213e10951d2fca6239b480022c0a021c
python_bin="${PYTHON_BIN:-python3.12}"
mkdir "$workspace/evidence" "$workspace/state"
for mode in stable candidate; do
  git clone --no-hardlinks --no-checkout "$repo" "$workspace/$mode"
  if [ "$mode" = stable ]; then sha="$stable"; else sha="$candidate"; fi
  git -C "$workspace/$mode" checkout --detach "$sha"
  test "$(git -C "$workspace/$mode" rev-parse HEAD)" = "$sha"
  printf '%s\n' "$sha" > "$workspace/evidence/$mode-commit.txt"
  "$python_bin" -m venv "$workspace/venv-$mode"
  py="$workspace/venv-$mode/bin/python"
  "$py" -m pip install -r "$workspace/$mode/requirements.txt" > "$workspace/evidence/$mode-install.log" 2>&1
  "$py" -m pip check
  "$py" -m pip freeze > "$workspace/evidence/$mode-packages.txt"
  sha256sum "$workspace/$mode/requirements.txt" > "$workspace/evidence/$mode-requirements.sha256"
done
unset ACPA_EXPERIMENTAL_DB ACPA_EXPERIMENTAL_REVIEW_CONFIG ACPA_EXPERIMENTAL_REVIEW_CONFIG_SHA256
(cd "$workspace/candidate" && "$workspace/venv-candidate/bin/python" scripts/build_experimental_register.py --db "$workspace/state/candidate-register.sqlite" --date 2026-11-28)
sha256sum "$workspace/state/candidate-register.sqlite" > "$workspace/evidence/register.sha256"
(cd "$workspace/stable" && exec env ACPA_EXPERIMENTAL_ECOSYSTEM=0 ACPA_EXPERIMENTAL_INTERNAL_REVIEW=0 ACPA_FEEDBACK_PATH="$workspace/state/stable-votes.jsonl" "$workspace/venv-stable/bin/python" -m streamlit run app.py --server.address=127.0.0.1 --server.port=8510 --server.headless=true) > "$workspace/evidence/stable-server.log" 2>&1 &
p1=$!
(cd "$workspace/candidate" && exec env ACPA_EXPERIMENTAL_ECOSYSTEM=1 ACPA_EXPERIMENTAL_INTERNAL_REVIEW=0 ACPA_EXPERIMENTAL_DB="$workspace/state/candidate-register.sqlite" ACPA_FEEDBACK_PATH="$workspace/state/candidate-votes.jsonl" "$workspace/venv-candidate/bin/python" -m streamlit run app.py --server.address=127.0.0.1 --server.port=8511 --server.headless=true) > "$workspace/evidence/candidate-server.log" 2>&1 &
p2=$!
trap 'kill "$p1" "$p2" 2>/dev/null || true' EXIT
for port in 8510 8511; do
  for i in {1..60}; do
    if curl -fsS "http://127.0.0.1:$port/_stcore/health" >/dev/null; then break; fi
    sleep 1
  done
  curl -fsS "http://127.0.0.1:$port/_stcore/health"
done
if [ "${F3_TEST_SCRIPT:-}" != "" ]; then
  "$python_bin" "$F3_TEST_SCRIPT" "$workspace/evidence"
else
  echo "Stable: http://127.0.0.1:8510 ; Candidate: http://127.0.0.1:8511"
  echo "Synthetic data only. Ctrl+C to stop both instances."
  wait -n "$p1" "$p2"
fi
sha256sum -c "$workspace/evidence/register.sha256"
for mode in stable candidate; do
  git -C "$workspace/$mode" diff --exit-code
  git -C "$workspace/$mode" diff --cached --exit-code
done
