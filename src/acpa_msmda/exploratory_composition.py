"""Exploratory per-function leads; never promotes candidates to admitted configurations."""
from .real_catalog import recommend
from .keywords import keywords_in, ACTIVITIES

FUNCTION_TERMS = {
    "F01": "planification", "F02": "equipes ateliers", "F03": "evaluation mesure",
    "F04": "video tactique", "F05": "entrainement", "F06": "mesure chronometrage",
    "F07": "video analyse", "F08": "score equipes", "F09": "inclusion",
    "F10": "evaluation mesure", "F11": "", "F12": "", "F13": "",
    "F14": "analyse video", "F15": "tournoi equipes",
}

def explore(required, optional, offline, budget, devices, request="", *, recommender=recommend):
    """Return distinct leads by need, not claims of compatibility or coverage."""
    activities = sorted(set(keywords_in(request)) & ACTIVITIES)
    result = []
    for function in dict.fromkeys([*required, *optional]):
        terms = FUNCTION_TERMS.get(function, "")
        candidates = []
        if terms and devices > 0:
            query = " ".join([terms, *activities, "sans connexion" if offline else "", "gratuit" if budget == 0 else ""])
            wanted = set(keywords_in(terms))
            for tool in recommender(query)["matches"]:
                if not wanted.intersection(tool.get("matched_terms", [])):
                    continue
                if offline and (tool.get("requirement") == "internet" or not tool.get("offline_hint")):
                    continue
                if budget == 0 and tool.get("device"):
                    continue
                if not tool.get("source_url"):
                    continue
                candidates.append({"id": tool["id"], "name": tool["name"], "source_url": tool["source_url"]})
                if len(candidates) == 3:
                    break
        result.append({"function": function, "tools": candidates})
    return result
