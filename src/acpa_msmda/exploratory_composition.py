"""Contextual documentary leads; never equate lexical matching with admission."""
from itertools import combinations
from urllib.parse import urlsplit
from .real_catalog import recommend, load_real_tools, VERIFIED, NOT_EPS, DEVICE_BRANDS
from .keywords import keywords_in, ACTIVITIES
from .context_engine import normalize_text
from .store_info import works_offline
from .scoring import relevant
from .exploratory_role_evidence import role_evidence, cost_priority, fit_priority

FUNCTION_TERMS = {
    "F01": "planification", "F02": "equipes ateliers", "F03": "evaluation mesure",
    "F04": "video tactique", "F05": "entrainement", "F06": "mesure chronometrage",
    "F07": "video analyse", "F08": "score equipes", "F09": "inclusion",
    "F10": "evaluation mesure", "F11": "", "F12": "", "F13": "",
    "F14": "analyse video", "F15": "tournoi equipes",
}
# Only explicit phrases, not generic words such as "safe", "share" or "learn".
EXPLICIT = {
    "F11": ("class messaging", "teacher parent communication", "communication parents",
            "learning management system", "messagerie de classe", "classroom communication",
            "التواصل مع أولياء الأمور"),
    "F12": ("quiz", "flashcards", "learning resources", "ressources pédagogiques",
            "interactive lessons", "cours interactifs", "موارد تعليمية"),
    "F13": ("first aid", "premiers secours", "emergency alert", "alerte d'urgence",
            "privacy protection", "protection des données", "الإسعافات الأولية"),
}

PLATFORM_FAMILIES = ("ios", "android", "windows", "macos", "linux", "web")
    
def platform_families(tool):
    """Distribution/declared platform hints, not verified contextual compatibility."""
    labels = " ".join(str(p).casefold() for p in tool.get("platforms", []))
    groups = set()
    for key, words in {
        "ios": ("iphone", "ipad", "ios", "ipados"),
        "android": ("android",), "windows": ("windows",),
        "macos": ("macos", "mac os", "os x"), "linux": ("linux",),
        "web": ("web", "browser", "navigateur")
    }.items():
        if any(word in labels for word in words):
            groups.add(key)
    if not groups and not labels:
        host = (urlsplit(tool.get("source_url") or "").hostname or "").lower()
        if host == "apps.apple.com":
            groups.add("ios")
        elif host in ("f-droid.org", "play.google.com") or host.endswith(".aptoide.com"):
            groups.add("android")
    return groups

def _phrase_hits(text, phrases):
    normalized = " " + " ".join(normalize_text(text).split()) + " "
    return [p for p in phrases if " " + " ".join(normalize_text(p).split()) + " " in normalized]

def _document(tool):
    return " ".join([tool.get("name", ""), *tool.get("uses", []),
                     *tool.get("features_announced", [])])

# Explicit sport names in titles are a scope signal, not a classification
# of all tools. General conditioning and measurement can be cross-APS.
CONDITIONING = frozenset({"course", "endurance", "vitesse", "intervalles", "marche",
    "musculation", "renforcement", "souplesse", "echauffement", "saut"})
SPECIALIZED = ACTIVITIES - CONDITIONING
SPORT_VARIANTS = {"voile": ("kitesurfing", "kiteboarding", "kitefoiling", "windsurfing"),
                  "surf": ("surfboard", "bodyboarding")}
ROLE_CUES = {
    "F03": ("diagnostic assessment", "fitness test", "physical fitness test", "beep test", "bleep test",
            "shuttle run", "cooper test", "luc leger", "yo yo test", "yoyo test", "motor test",
            "assessment rubric", "baseline assessment", "fitness assessment", "vertical jump test",
            "test physique", "test moteur", "test de cooper", "test navette", "test de leger",
            "evaluation diagnostique", "اختبار بدني", "اختبار اللياقة البدنية"),
    "F10": ("gradebook", "grade book", "rubric", "assessment record", "workout logger",
            "training log", "progress tracking", "record results", "suivi des eleves",
            "carnet de notes", "journal de bord", "تتبع النتائج"),
    "F05": ("interval timer", "workout timer", "circuit training", "exercise timer",
            "training drills", "chronometre", "minuteur"),
    "F04": ("video analysis", "slow motion", "tactical board", "video feedback",
            "analyse video", "ralenti", "tableau tactique"),
    "F02": ("team generator", "random teams", "team picker", "group generator",
            "rotation timer", "generateur d equipes"),
    "F06": ("stopwatch", "lap timer", "chronometre", "measurement", "mesure"),
}

def _activities(text):
    found = set(keywords_in(text)) & ACTIVITIES
    for activity, variants in SPORT_VARIANTS.items():
        if _phrase_hits(text, variants):
            found.add(activity)
    return found

def _scope(tool, activities):
    title = _activities(tool.get("name", ""))
    specialized = title & SPECIALIZED
    if specialized and not specialized.intersection(activities):
        return None
    if activities and title and not title.intersection(activities):
        return "conditioning_adaptation"
    if specialized:
        return "activity_specific"
    if title & CONDITIONING:
        return "conditioning_adaptation" if not title.intersection(activities) else "activity_specific"
    return "not_specialized_by_title"

def _lead(tool, function, wanted, offline, budget, activities=()):
    scope = _scope(tool, set(activities))
    if scope is None:
        return None
    url = tool.get("source_url") or ""
    parsed = urlsplit(url)
    if parsed.scheme != "https" or not parsed.hostname:
        return None
    store = tool.get("store") or {}
    if store.get("available") is False or NOT_EPS.search(tool["name"]):
        return None
    rated = tool.get("criteria_scores")
    if rated and (not relevant(rated) or (offline and rated.get("C6") == 1.0)):
        return None  # preserve the existing catalogue eligibility exclusions
    if tool.get("device") or tool.get("requirement") == "materiel" or DEVICE_BRANDS.search(tool["name"]):
        return None  # no supplementary equipment was declared
    if offline and (tool.get("requirement") == "internet" or store.get("uses_internet") is True
                    or not works_offline(tool)):
        return None
    price = store.get("price") or ""
    # Free download is not verified free use. Known paid downloads excluded at zero budget.
    paid = bool(_phrase_hits(str(price), ("payant", "payante", "paid", "مدفوع")))
    if budget == 0 and paid:
        return None
    qualification = role_evidence(url, function)
    # A coach subscription/trial is not a durable zero-budget path.
    # Unknown costs remain conditional, never verified free.
    if budget == 0 and qualification["cost"] == "paid_plan_trial":
        return None
    # A grade book, timer or individual log does not establish a diagnostic
    # protocol. Use explicit role cues only to prioritize lexical leads.
    cue_terms = _phrase_hits(_document(tool), ROLE_CUES.get(function, ()))
    cue = bool(cue_terms)
    documented_terms = {k for term in tool.get("uses", []) for k in keywords_in(term)}
    # Generic plan/schedule terms buried in store descriptions are insufficient for planning.
    if function == "F01" and "planification" not in keywords_in(_document(tool)):
        return None
    explicit_hits = _phrase_hits(_document(tool), EXPLICIT.get(function, ()))
    documented = bool(wanted & documented_terms and tool.get("evidence_status") in VERIFIED)
    if function in EXPLICIT:
        documented = bool(explicit_hits and tool.get("evidence_status") in VERIFIED
                          and _phrase_hits(" ".join(tool.get("uses", [])), EXPLICIT[function]))
    return {"id": tool["id"], "name": tool["name"], "source_url": url,
            "evidence": "documentary" if documented else "lexical",
            "matched_terms": sorted((wanted & set(tool.get("matched_terms", []))) or explicit_hits),
            "role_qualification": qualification, "context_scope": scope, "role_cue": cue, "cue_terms": cue_terms, "price_label": str(price), "offline_announced": works_offline(tool),
            "platforms": list(store.get("platforms") or []),
            "privacy_verified": False, "accessibility_verified": False,
            "session_cost_verified": False, "device_capacity_verified": False}

def explore(required, optional, offline, budget, devices, request="", *, recommender=recommend,
            loader=None, lang="fr", platform=None):
    """Per-need search with an activity-aware pass and a general functional fallback."""
    if platform is not None and platform not in PLATFORM_FAMILIES:
        raise ValueError("Unknown platform family")
    if budget < 0 or devices < 0:
        raise ValueError("Invalid context")
    # Keep injected catalogue/recommender sources isolated.
    loader = loader if loader is not None else (load_real_tools if recommender is recommend else lambda: [])
    activities = sorted(_activities(request))
    functions = list(dict.fromkeys([*required, *optional]))
    extra = None
    result = []
    for function in functions:
        terms = FUNCTION_TERMS.get(function, "")
        wanted = set(keywords_in(terms))
        candidates = {}
        if devices > 0:
            if terms:
                # General functional tools must not vanish merely because an APS was specified.
                for activity_terms in (activities, []) if activities else ([],):
                    query = " ".join([terms, *activity_terms,
                        "sans connexion" if offline else "", "gratuit" if budget == 0 else "",
                        "بالعربية" if lang == "ar" else ""])
                    for rank, tool in enumerate(recommender(query)["matches"]):
                        if not wanted.intersection(tool.get("matched_terms", [])):
                            continue
                        lead = _lead(tool, function, wanted, offline, budget, activities)
                        if lead:
                            key = (lead["context_scope"] == "conditioning_adaptation", not lead["role_cue"], fit_priority(lead["role_qualification"]), cost_priority(lead["role_qualification"]), lead["evidence"] != "documentary", bool(activities and not activity_terms), rank, lead["id"])
                            if lead["id"] not in candidates or key < candidates[lead["id"]][0]:
                                candidates[lead["id"]] = (key, lead)
            elif function in EXPLICIT:
                if extra is None:
                    extra = loader()
                for tool in extra:
                    hits = _phrase_hits(_document(tool), EXPLICIT[function])
                    if not hits:
                        continue
                    lead = _lead(tool, function, wanted, offline, budget, activities)
                    if lead:
                        key = (lead["context_scope"] == "conditioning_adaptation", not lead["role_cue"], fit_priority(lead["role_qualification"]), cost_priority(lead["role_qualification"]), lead["evidence"] != "documentary", False, -len(hits), lead["id"])
                        candidates[lead["id"]] = (key, lead)
        # Diagnostic is not a synonym for tracking or grade storage. Search
        # explicit test terms in existing names/uses/features even if the
        # generic recommendation vocabulary did not retrieve that entry.
        if function == "F03" and devices > 0:
            if extra is None:
                extra = loader()
            for tool in extra:
                if not _phrase_hits(_document(tool), ROLE_CUES["F03"]):
                    continue
                lead = _lead(tool, function, wanted, offline, budget, activities)
                if not lead:
                    continue
                key = (lead["context_scope"] == "conditioning_adaptation", not lead["role_cue"],
                       fit_priority(lead["role_qualification"]), cost_priority(lead["role_qualification"]),
                       lead["evidence"] != "documentary", bool(activities), 100000, lead["id"])
                if lead["id"] not in candidates or key < candidates[lead["id"]][0]:
                    candidates[lead["id"]] = (key, lead)
        # Retain at most three candidates per family and per need. A single global
        # shortlist can erase the only viable iOS/Android alternatives.
        selected, conditional = [], []
        counts, conditional_counts = {}, {}
        for _, lead in sorted(candidates.values(), key=lambda v: v[0]):
            # Mere F03 lexical associations remain visible, but do not count
            # toward the composition's diagnostic coverage.
            indirect = function == "F03" and not lead["role_cue"]
            target, quota = (conditional, conditional_counts) if indirect else (selected, counts)
            families = platform_families(lead) or {"unknown"}
            if platform is not None:
                families &= {platform}
            available = [p for p in families if quota.get(p, 0) < 3]
            if not available:
                continue
            target.append(lead)
            for p in available:
                quota[p] = quota.get(p, 0) + 1
        result.append({"function": function, "tools": selected, "conditional_tools": conditional})
    return result

def compose(rows, required, optional, limit=3, platform=None):
    """Search within one declared distribution family; unknown platform means single-tool only."""
    if platform is not None and platform not in PLATFORM_FAMILIES:
        raise ValueError("Unknown platform family")
    required, optional = set(required), set(optional) - set(required)
    by_family = {}
    for row in rows:
        counts = {}
        for rank, tool in enumerate(row["tools"]):
            for family in sorted(platform_families(tool) or {"unknown"}):
                if platform is not None and platform != family:
                    continue
                if counts.get(family, 0) >= 3:
                    continue
                counts[family] = counts.get(family, 0) + 1
                pool = by_family.setdefault(family, {})
                entry = pool.setdefault(tool["id"], {**tool, "roles": set(), "role_evidence": {}, "role_qualifications": {}, "role_cues": {}, "role_cue_terms": {}, "ranks": {}})
                role = row["function"]
                entry["roles"].add(role)
                entry["role_evidence"][role] = tool.get("evidence", "lexical")
                entry["role_qualifications"][role] = tool.get("role_qualification", {"cost":"unknown","fit":"unknown"})
                entry["role_cues"][role] = tool.get("role_cue", False)
                entry["role_cue_terms"][role] = tool.get("cue_terms", [])
                entry["ranks"][role] = rank
    best_all = []
    for family, pool in by_family.items():
        best = []
        max_size = min(1 if family == "unknown" else (4 if limit == 3 else limit), len(pool))
        for size in range(1, max_size + 1):
            if size > limit and best and -best[0][0][0] == len(required):
                break
            for group in combinations(pool.values(), size):
                # Do not propose the same named technology twice; not an identity merge.
                if len({normalize_text(x["name"]) for x in group}) != size:
                    continue
                roles = set().union(*(x["roles"] for x in group))
                if not roles & required:
                    continue
                documented = {role for x in group for role, evidence in x["role_evidence"].items() if evidence == "documentary"}
                if size > limit and (not best or len(roles & required) <= -best[0][0][0]):
                    continue
                qualifications = {role: [x["role_qualifications"][role] for x in group if role in x["roles"]] for role in roles}
                fit = sum(min(fit_priority(q) for q in qualifications[role]) for role in roles & required)
                cost = sum(min(cost_priority(q) for q in qualifications[role]) for role in roles & required)
                role_cues = {role for x in group for role, cue in x["role_cues"].items() if cue}
                adapted = {role for role in roles & required
                           if all(x.get("context_scope") == "conditioning_adaptation"
                                  for x in group if role in x["roles"])}
                key = (-len(roles & required), family == "unknown", len(adapted), -len(role_cues & required), fit, cost, -len(documented & required),
                       -len(roles & optional), size, sum(min(x["ranks"].values()) for x in group),
                       tuple(sorted(x["id"] for x in group)))
                best.append((key, group, roles, family))
                best.sort(key=lambda x: x[0])
                del best[3:]
        best_all.extend(best)
    def pack(group, roles, family):
        return {"tools": [{**{k:v for k,v in x.items() if k not in ("roles","ranks","role_qualification","role_cue","cue_terms")},
                            "roles": sorted(x["roles"])} for x in group],
                "platform_family": family, "platform_compatibility_verified": False,
                "missing": sorted(required - roles), "missing_optional": sorted(optional - roles)}
    if not best_all:
        return {**pack([], set(), platform or "unknown"), "alternatives": []}
    best_all.sort(key=lambda x: x[0])
    unique, seen = [], set()
    for _, group, roles, family in best_all:
        ids = tuple(sorted(x["id"] for x in group))
        if ids in seen:
            continue
        seen.add(ids)
        unique.append(pack(group, roles, family))
    first = unique[0]
    # Prefer an alternative from a different distribution family if it covers
    # as many required needs, otherwise keep the better coverage.
    remaining = sorted(unique[1:], key=lambda x: (len(x["missing"]), x["platform_family"] == first["platform_family"]))
    return {**first, "alternatives": remaining[:2]}
