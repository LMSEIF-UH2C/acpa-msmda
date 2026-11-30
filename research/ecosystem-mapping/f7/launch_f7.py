#!/usr/bin/env python3
"""F7: prepare two pinned local demos, then launch without package downloads.
Python 3.12; Git; synthetic data only. No public deployment.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import socket
import subprocess
import sys
import time
import urllib.request

REPO = "https://github.com/LMSEIF-UH2C/acpa-msmda.git"
VERSIONS = {
    "stable": ("b4727bf9f200ee58c7b0920f9f153ef4ae05127d", 8510),
    "candidate": ("09420373213e10951d2fca6239b480022c0a021c", 8511),
}

# Keep the historically accepted A6 profile unchanged. The v3 profile is an
# explicit opt-in, pinned to the exact technically tested deployment commit.
PROFILES = {
    "a6": VERSIONS,
    "v3": {**VERSIONS, "candidate": ("58fa46f9b5c0d481bf836560c8df729b67c24b6d", 8511)},
    "v3-final": {**VERSIONS, "candidate": ("51781611b0bb3524daba432bde63c7e544575c76", 8511)},
}

def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def run(*args, cwd=None, env=None):
    subprocess.run([str(x) for x in args], cwd=cwd, env=env, check=True)

def output(*args, cwd=None, env=None):
    return subprocess.check_output([str(x) for x in args], cwd=cwd, env=env, text=True).strip()

def python_for(workspace, mode):
    return workspace / ("venv-" + mode) / ("Scripts/python.exe" if os.name == "nt" else "bin/python")

def clean_env():
    env = {k: v for k, v in os.environ.items() if not k.startswith(("ACPA_", "PIP_")) and k not in ("PYTHONPATH", "PYTHONHOME")}
    env.update(PIP_DISABLE_PIP_VERSION_CHECK="1", PIP_CONFIG_FILE=os.devnull, STREAMLIT_BROWSER_GATHER_USAGE_STATS="false")
    return env

def check_source(workspace, mode, versions=VERSIONS):
    source = workspace / mode
    if output("git", "rev-parse", "HEAD", cwd=source) != versions[mode][0]:
        raise RuntimeError("Unexpected commit: " + mode)
    if output("git", "status", "--porcelain", "--untracked-files=no", cwd=source):
        raise RuntimeError("Tracked source files changed: " + mode)

def prepare(workspace, repo, profile="a6"):
    versions = PROFILES[profile]
    workspace.mkdir(parents=True, exist_ok=True)
    if any(workspace.iterdir()):
        raise RuntimeError("Preparation requires a new empty workspace")
    evidence = workspace / "evidence"
    evidence.mkdir()
    (workspace / "state").mkdir()
    manifest = {"python": platform.python_version(), "platform": platform.platform(), "architecture": platform.machine(), "profile": profile, "versions": {}}
    env = clean_env()
    for mode, (sha, port) in versions.items():
        source = workspace / mode
        wheels = workspace / ("wheels-" + mode)
        wheels.mkdir()
        run("git", "clone", "--no-hardlinks", "--no-checkout", repo, source)
        run("git", "checkout", "--detach", sha, cwd=source)
        check_source(workspace, mode, versions)
        run(sys.executable, "-m", "venv", workspace / ("venv-" + mode))
        py = python_for(workspace, mode)
        req = source / "requirements.txt"
        # Network stage: fail explicitly if a compatible binary wheel is unavailable.
        run(py, "-m", "pip", "download", "--only-binary=:all:", "--dest", wheels, "-r", req, env=env)
        wheel_hashes = {p.name: digest(p) for p in sorted(wheels.glob("*.whl"))}
        if not wheel_hashes:
            raise RuntimeError("Empty wheelhouse")
        # Offline package installation: never consult package indexes or use a pip cache.
        run(py, "-m", "pip", "install", "--no-index", "--no-cache-dir", "--only-binary=:all:", "--find-links", wheels, "-r", req, env=env)
        run(py, "-m", "pip", "check", env=env)
        frozen = output(py, "-m", "pip", "freeze", env=env)
        (evidence / (mode + "-packages.txt")).write_text(frozen + "\n", encoding="utf-8")
        manifest["versions"][mode] = {"commit": sha, "port": port, "requirements_sha256": digest(req), "wheels": wheel_hashes, "pip_freeze": frozen}
    register = workspace / "state/candidate-register.sqlite"
    run(python_for(workspace, "candidate"), "scripts/build_experimental_register.py", "--db", register, "--date", "2026-11-28", cwd=workspace / "candidate", env=env)
    manifest["register_sha256"] = digest(register)
    for mode in versions:
        check_source(workspace, mode, versions)
    (workspace / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print("F7_PREPARED: disconnect Internet before running the start command.")

def verify(workspace, profile="a6"):
    versions = PROFILES[profile]
    manifest = json.loads((workspace / "manifest.json").read_text(encoding="utf-8"))
    if manifest.get("profile", "a6") != profile:
        raise RuntimeError("Workspace profile mismatch; use the profile selected at preparation")
    if manifest["architecture"] != platform.machine() or manifest["python"] != platform.python_version() or manifest["platform"] != platform.platform():
        raise RuntimeError("Use the same OS, architecture and Python version as preparation")
    if digest(workspace / "state/candidate-register.sqlite") != manifest["register_sha256"]:
        raise RuntimeError("Experimental register changed")
    env = clean_env()
    for mode, (sha, port) in versions.items():
        check_source(workspace, mode, versions)
        v = manifest["versions"][mode]
        if v["commit"] != sha or v["port"] != port or digest(workspace / mode / "requirements.txt") != v["requirements_sha256"]:
            raise RuntimeError("Version manifest mismatch: " + mode)
        wheels = workspace / ("wheels-" + mode)
        if {p.name: digest(p) for p in sorted(wheels.glob("*.whl"))} != v["wheels"]:
            raise RuntimeError("Wheelhouse integrity mismatch: " + mode)
        py = python_for(workspace, mode)
        run(py, "-m", "pip", "check", env=env)
        if output(py, "-m", "pip", "freeze", env=env) != v["pip_freeze"]:
            raise RuntimeError("Installed packages changed: " + mode)
    return manifest

def check_port(port):
    with socket.socket() as s:
        s.bind(("127.0.0.1", port))

def health(process, port):
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    deadline = time.monotonic() + 90
    while time.monotonic() < deadline:
        if process.poll() is not None:
            raise RuntimeError("Server exited; consult evidence logs")
        try:
            with opener.open("http://127.0.0.1:" + str(port) + "/_stcore/health", timeout=2) as response:
                if response.status == 200 and response.read().strip() == b"ok":
                    return
        except (OSError, urllib.error.URLError):
            pass
        time.sleep(1)
    raise RuntimeError("Health check timed out: " + str(port))

def start(workspace, smoke, profile="a6"):
    versions = PROFILES[profile]
    manifest = verify(workspace, profile)
    for _, port in versions.values():
        check_port(port)
    processes = []
    logs = []
    try:
        for mode, (_, port) in versions.items():
            env = clean_env()
            env.update(ACPA_EXPERIMENTAL_ECOSYSTEM="1" if mode == "candidate" else "0",
                       ACPA_EXPERIMENTAL_INTERNAL_REVIEW="0",
                       ACPA_FEEDBACK_PATH=str(workspace / "state" / (mode + "-votes.jsonl")))
            if mode == "candidate":
                env["ACPA_EXPERIMENTAL_DB"] = str(workspace / "state/candidate-register.sqlite")
            log = (workspace / "evidence" / (mode + "-server.log")).open("ab")
            logs.append(log)
            p = subprocess.Popen([str(python_for(workspace, mode)), "-m", "streamlit", "run", "app.py",
                                  "--server.address=127.0.0.1", "--server.port=" + str(port),
                                  "--server.headless=true", "--browser.gatherUsageStats=false"],
                                 cwd=workspace / mode, env=env, stdout=log, stderr=subprocess.STDOUT)
            processes.append(p)
            health(p, port)
            print(mode + " ready: http://127.0.0.1:" + str(port), flush=True)
        print("F7_LOCAL_HEALTH_PASS (not proof of physical offline use)", flush=True)
        if not smoke:
            print("Open both local URLs in your browser. Ctrl+C stops both servers.", flush=True)
            while all(p.poll() is None for p in processes):
                time.sleep(1)
            raise RuntimeError("One server exited; consult evidence logs")
    except KeyboardInterrupt:
        print("Stopping local servers.")
    finally:
        for p in processes:
            if p.poll() is None:
                p.terminate()
        for p in processes:
            try:
                p.wait(timeout=10)
            except subprocess.TimeoutExpired:
                p.kill()
                p.wait()
        for log in logs:
            log.close()
        if digest(workspace / "state/candidate-register.sqlite") != manifest["register_sha256"]:
            raise RuntimeError("Register changed during launch")
        for mode in versions:
            check_source(workspace, mode, versions)

def main():
    if sys.version_info[:2] != (3, 12):
        raise SystemExit("Python 3.12 required")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("prepare", "verify", "start"))
    parser.add_argument("workspace", type=Path)
    parser.add_argument("--repo", default=REPO, help="Git repository URL or local clone with both commits")
    parser.add_argument("--smoke", action="store_true", help="Stop after both local health checks")
    parser.add_argument("--profile", choices=tuple(PROFILES), default="a6",
                        help="a6: accepted historical candidate; v3: previous consolidated preview SHA; v3-final: current PR84 delivery")
    args = parser.parse_args()
    workspace = args.workspace.expanduser().resolve()
    if args.action == "prepare":
        prepare(workspace, args.repo, args.profile)
    elif args.action == "verify":
        verify(workspace, args.profile)
        print("F7_INTEGRITY_PASS")
    else:
        start(workspace, args.smoke, args.profile)

if __name__ == "__main__":
    main()
