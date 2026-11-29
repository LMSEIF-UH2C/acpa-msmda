"""Conservative, editable text proposals for the experimental decision form.

Recognition is lexical, not a validated classifier. No admission or recommendation
is made here. Unspecified or ambiguous constraints are left unset.
"""
import re
from .context_engine import normalize_text
from .session_context import context_proposal

FUNCTION_TERMS = {
    "F01": ("planifier", "planification", "plan a lesson", "lesson planning", "التخطيط"),
    "F02": ("organiser les groupes", "organiser les ateliers", "organize groups", "organize stations", "تنظيم المجموعات"),
    "F03": ("diagnostiquer", "diagnostic initial", "initial assessment", "تشخيص"),
    "F04": ("expliquer", "démontrer", "démonstration", "explain", "demonstrate", "demonstration", "شرح", "عرض"),
    "F05": ("favoriser la pratique", "augmenter le temps moteur", "support practice", "practice time", "تعزيز الممارسة"),
    "F06": ("observer", "mesurer", "chronométrer", "chronométrage", "observe", "measure", "time performances", "stopwatch", "قياس", "ملاحظة", "توقيت"),
    "F07": ("feedback", "rétroaction", "corriger les gestes", "give feedback", "التغذية الراجعة"),
    "F08": ("arbitrer", "coopérer", "officiate", "cooperate", "التحكيم", "التعاون"),
    "F09": ("différencier", "inclure", "differentiate", "include pupils", "التمايز", "الإدماج"),
    "F10": ("évaluer", "suivre les progrès", "assess", "track progress", "التقييم", "تتبع التقدم"),
    "F11": ("communiquer", "continuité pédagogique", "communicate", "learning continuity", "التواصل"),
    "F12": ("développer les connaissances", "develop knowledge", "تنمية المعارف"),
    "F13": ("sécurité", "confidentialité", "safety", "privacy", "السلامة", "الخصوصية"),
    "F14": ("analyser ma pratique", "analyser la pratique enseignante", "analyze teaching practice", "تحليل الممارسة التدريسية"),
    "F15": ("sport scolaire", "school sports", "الرياضة المدرسية"),
}


def propose(text: str) -> dict:
    normalized = " " + " ".join(normalize_text(text).split()) + " "
    def has(phrase):
        return " " + " ".join(normalize_text(phrase).split()) + " " in normalized
    # Matches are suggestions only; negations and optionality are not inferred.
    functions = [code for code, terms in FUNCTION_TERMS.items() if any(has(term) for term in terms)]
    shared = context_proposal(text)
    budget_values = {int(n) for n in re.findall(r"(?<![\w.,])(\d{1,6})\s*(?:dh|mad|درهم)(?!\w)", text.casefold())}
    # Require an explicit zero-budget phrase or a single stated amount with budget wording.
    if any(has(x) for x in ("sans budget", "no budget", "zero budget", "بدون ميزانية")):
        budget_values.add(0)
    budget = next(iter(budget_values)) if len(budget_values) == 1 and any(has(x) for x in ("budget", "ميزانية", "sans budget", "no budget")) else None
    # Decimal or range amounts are intentionally not interpreted.
    if re.search(r"\d+[.,]\d+|\d+\s*[-–]\s*\d+|\b(?:entre|between|environ|about|maximum|max)\b", text.casefold()):
        budget = None
    if budget is not None and not 0 <= budget <= 100000:
        budget = None
    device_values = {int(n) for n in re.findall(r"(?<![\w.,])(\d{1,3})\s*(?:smartphones?|téléphones?|telephones?|phones?|tablettes?|tablets?|أجهزة|هواتف)(?!\w)", text.casefold())}
    if any(has(x) for x in ("un seul smartphone", "un smartphone", "one smartphone", "one phone", "هاتف واحد", "جهاز واحد")):
        device_values.add(1)
    if any(has(x) for x in ("aucun appareil", "no devices", "بدون أجهزة")):
        device_values.add(0)
    devices = next(iter(device_values)) if len(device_values) == 1 else None
    if re.search(r"\d+\s*[-–]\s*\d+|\b(?:entre|between|environ|about)\b", text.casefold()):
        devices = None
    if devices is not None and not 0 <= devices <= 100:
        devices = None
    offline = True if shared.get("connectivity") == "Aucune" else None
    # Do not interpret weak connectivity as an explicit permission to use Internet.
    return {"functions": functions, "budget": budget, "devices": devices, "offline": offline, "shared": shared}
