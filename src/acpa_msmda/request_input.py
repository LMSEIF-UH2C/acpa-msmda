"""Shared acquisition and understanding UI for both Explore pathways."""
from . import session_context as ctx, voice, decision
from .understanding import understand
from .keywords import label as keyword_label
from .i18n import t


def render_request(st, session, *, store_key, voice_key, event_key, placeholder, height=95):
    """Render the same dictation, editable text and explanation in both pathways.

    Independent drafts prevent one route from silently overwriting another.
    Returns the original text and the existing engine's recognized parameters.
    """
    st.caption(t("La dictée est facultative. Le navigateur peut transmettre l’audio à son service de reconnaissance vocale ; ACPA/MSMDA reçoit le texte reconnu."))
    spoken = voice.dictation(voice_key)
    if spoken and spoken.get("at") != ctx.get(session, event_key):
        ctx.put(session, event_key, spoken.get("at"))
        before = (ctx.get(session, store_key) or "").strip()
        ctx.put(session, store_key, (f"{before}, {spoken['text']}" if before else spoken["text"])[:1000])
    request = st.text_area(t("Activité, objectif et contraintes"), placeholder=placeholder,
                           max_chars=1000, height=height, **ctx.bind(session, store_key, ""))
    items = understand(request)
    if items:
        st.caption(t("Compris : ") + " · ".join(decision.understood_labels(items, keyword_label)))
    return request, items
