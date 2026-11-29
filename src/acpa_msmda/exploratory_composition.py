"""Contextual documentary leads; never equate lexical matching with admission."""
from itertools import combinations
from urllib.parse import urlsplit
from .real_catalog import recommend, load_real_tools, VERIFIED, NOT_EPS, DEVICE_BRANDS
from .keywords import keywords_in, ACTIVITIES
from .context_engine import normalize_text
from .store_info import works_offline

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

def _phrase_hits(text, phrases):
    normalized = " " + " ".join(normalize_text(text).split()) + " "
    return [p for p in phrases if " " + " ".join(normalize_text(p).split()) + " " in normalized]

def _document(tool):
    return " ".join([tool.get("name", ""), *tool.get("uses", []),
                     *tool.get("features_announced", [])])

def _lead(tool, function, wanted, offline, budget):
    url = tool.get("source_url") or ""
    parsed = urlsplit(url)
    if parsed.scheme != "https" or not parsed.hostname:
        return None
    store = tool.get("store") or {}
    if store.get("available") is False or NOT_EPS.search(tool["name"]):
        return None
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
    documented_terms = {k for term in tool.get("uses", []) for k in keywords_in(term)}
    explicit_hits = _phrase_hits(_document(tool), EXPLICIT.get(function, ()))
    documented = bool(wanted & documented_terms and tool.get("evidence_status") in VERIFIED)
    if function in EXPLICIT:
        documented = bool(explicit_hits and tool.get("evidence_status") in VERIFIED
                          and _phrase_hits(" ".join(tool.get("uses", [])), EXPLICIT[function]))
    return {"id": tool["id"], "name": tool["name"], "source_url": url,
            "evidence": "documentary" if documented else "lexical",
            "matched_terms": sorted((wanted & set(tool.get("matched_terms", []))) or explicit_hits),
            "price_label": str(price), "offline_announced": works_offline(tool),
            "platforms": list(store.get("platforms") or []),
            "privacy_verified": False, "accessibility_verified": False,
            "session_cost_verified": False, "device_capacity_verified": False}

def explore(required, optional, offline, budget, devices, request="", *, recommender=recommend,
            loader=load_real_tools, lang="fr"):
    """Per-need search with an activity-aware pass and a general functional fallback."""
    if budget < 0 or devices < 0:
        raise ValueError("Invalid context")
    activities = sorted(set(keywords_in(request)) & ACTIVITIES)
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
                        lead = _lead(tool, function, wanted, offline, budget)
                        if lead:
                            key = (lead["evidence"] != "documentary", bool(activities and not activity_terms), rank, lead["id"])
                            if lead["id"] not in candidates or key < candidates[lead["id"]][0]:
                                candidates[lead["id"]] = (key, lead)
            elif function in EXPLICIT:
                if extra is None:
                    extra = loader()
                for tool in extra:
                    hits = _phrase_hits(_document(tool), EXPLICIT[function])
                    if not hits:
                        continue
                    lead = _lead(tool, function, wanted, offline, budget)
                    if lead:
                        key = (lead["evidence"] != "documentary", False, -len(hits), lead["id"])
                        candidates[lead["id"]] = (key, lead)
        result.append({"function": function, "tools": [v[1] for v in sorted(candidates.values(), key=lambda v: v[0])[:3]]})
    return result

def compose(rows, required, optional, limit=3):
    """Rank bounded combinations by required coverage, documented roles, optional needs and size."""
    pool = {}
    required, optional = set(required), set(optional) - set(required)
    for row in rows:
        for rank, tool in enumerate(row["tools"]):
            entry = pool.setdefault(tool["id"], {**tool, "roles": set(), "role_evidence": {}, "ranks": {}})
            role = row["function"]
            entry["roles"].add(role)
            entry["role_evidence"][role] = tool.get("evidence", "lexical")
            entry["ranks"][role] = rank
    best = []
    # Default remains three; allow one extra only to improve required coverage.
    max_size = min(4 if limit == 3 else limit, len(pool))
    for size in range(1, max_size + 1):
        for group in combinations(pool.values(), size):
            roles = set().union(*(x["roles"] for x in group))
            documented = {role for x in group for role, evidence in x["role_evidence"].items() if evidence == "documentary"}
            if size > limit and (not best or len(roles & required) <= -best[0][0][0]):
                continue
            key = (-len(roles & required), -len(documented & required), -len(roles & optional),
                   size, sum(min(x["ranks"].values()) for x in group), tuple(sorted(x["id"] for x in group)))
            best.append((key, group, roles))
            best.sort(key=lambda x: x[0])
            del best[3:]
    def pack(group, roles):
        return {"tools": [{**{k:v for k,v in x.items() if k not in ("roles","ranks")},
                            "roles": sorted(x["roles"])} for x in group],
                "missing": sorted(required - roles), "missing_optional": sorted(optional - roles)}
    if not best:
        return {**pack([], set()), "alternatives": []}
    return {**pack(best[0][1], best[0][2]), "alternatives": [pack(x[1], x[2]) for x in best[1:]]}
