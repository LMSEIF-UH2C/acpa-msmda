"""A5 experimental decision UI, separate real diagnostics and fictional simulation."""
from .experimental_ecosystem import GATES, inspect_documentary_register, solve_fixture

FUNCTION_LABELS = {
 "F01":("Planifier","التخطيط","Plan"),
 "F02":("Organiser","التنظيم","Organize"),
 "F03":("Diagnostiquer","التشخيص","Diagnose"),
 "F04":("Expliquer et démontrer","الشرح والعرض","Explain and demonstrate"),
 "F05":("Favoriser la pratique","تعزيز الممارسة","Support practice"),
 "F06":("Observer et mesurer","الملاحظة والقياس","Observe and measure"),
 "F07":("Réguler et donner du feedback","التقويم والتغذية الراجعة","Regulate and give feedback"),
 "F08":("Arbitrer et coopérer","التحكيم والتعاون","Officiate and cooperate"),
 "F09":("Différencier et inclure","التمايز والإدماج","Differentiate and include"),
 "F10":("Évaluer et suivre","التقييم والتتبع","Assess and track"),
 "F11":("Communiquer et assurer la continuité","التواصل والاستمرارية","Communicate and maintain continuity"),
 "F12":("Développer les connaissances","تنمية المعارف","Develop knowledge"),
 "F13":("Sécurité et confidentialité","السلامة والخصوصية","Safety and privacy"),
 "F14":("Analyser la pratique enseignante","تحليل الممارسة التدريسية","Analyze teaching practice"),
 "F15":("Organiser le sport scolaire","تنظيم الرياضة المدرسية","Organize school sport"),
}

def decision_context(required, optional, budget, devices, offline, unsupported):
    """Explicit session context; no inference from activity name."""
    return {"required":list(required),"optional":list(optional),"budget_mad":budget,
            "period":"session","devices":devices,"offline":offline,
            "unsupported_requirements":["UNMODELLED"] if unsupported else []}

def demonstration_context():
    return decision_context(["F04","F06","F07"],["F05"],0,1,True,False)

def demonstration_pool():
    def fixture(i, functions, phase):
        return {"id":i,"product":i,"mode":"TEST_FIXTURE","review":"FIXTURE_APPROVED",
                "gates":dict.fromkeys(GATES,"COMPATIBLE"),"offline":True,"cost":0,
                "period":"session","currency":"MAD","load":1,"device_slots":{phase:1},
                "functions":functions,"requires":[],"incompatible":[]}
    return [fixture("A",["F04"],"before"),fixture("B",["F06"],"during"),
            fixture("C",["F07"],"after")]

def render_decision(path, lang):
    import streamlit as st
    from sqlite3 import Error as SQLiteError
    def msg(fr, ar, en):
        return {"fr":fr,"ar":ar,"en":en}.get(lang,fr)
    def fn(code):
        return msg(*FUNCTION_LABELS[code])
    from . import session_context as ctx
    from .request_input import render_request
    from .i18n import t
    from .experimental_input import propose

    S = st.session_state
    st.subheader(msg("Composer un écosystème pédagogique","تركيب منظومة تربوية","Build a pedagogical ecosystem"))
    st.caption(msg("Écrivez ou dictez votre demande, puis confirmez les besoins et les contraintes.","اكتب أو أمل طلبك ثم أكد الحاجات والقيود.","Write or dictate your request, then confirm needs and constraints."))
    if st.button(t("Partir de ma séance : ") + ctx.summary(S), key="combine_from_session", icon=":material/assignment:"):
        ctx.put(S, "combine_request", ctx.search_query(S)[:1000])
    previous = ctx.get(S, "search_context")
    if previous and st.button(msg("Reprendre ma demande de sélection","استرجاع طلب الاختيار","Reuse my selection request"), key="combine_from_search"):
        ctx.put(S, "combine_request", previous[:1000])
    request, understood = render_request(st, S, store_key="combine_request", voice_key="combine_dictation",
                                         event_key="combine_dictation_at", height=110,
                                         placeholder=msg("Ex. relais, démontrer, chronométrer et donner un feedback, un smartphone, sans Internet, sans budget.",
                                                         "مثال: التتابع، شرح وقياس وتغذية راجعة، هاتف واحد، بدون إنترنت وبدون ميزانية.",
                                                         "E.g. relay, demonstrate, measure and give feedback, one smartphone, no Internet, no budget."))
    st.caption(t("N'indiquez ni nom ni identifiant d'élève."))
    proposal = propose(request)
    if proposal["functions"]:
        st.write(msg("Fonctions repérées — à confirmer","وظائف مقترحة للتأكيد","Detected functions — confirm") + ": " + ", ".join(fn(x) for x in proposal["functions"]))
    if st.button(msg("Préparer mes besoins","إعداد حاجاتي","Prepare my needs"), key="combine_prepare", type="primary", disabled=not request.strip()):
        # Explicit click only: replace the draft, not the shared context.
        ctx.put(S, "combine_draft", {"required": proposal["functions"], "optional": [],
                                    "budget": proposal["budget"], "devices": proposal["devices"],
                                    "offline": proposal["offline"], "unsupported": False})
        # A fresh form generation prevents stale frontend form state from overriding the new draft.
        ctx.put(S, "combine_form_generation", (ctx.get(S, "combine_form_generation") or 0) + 1)
        st.info(msg("Proposition à vérifier : corrigez notamment les besoins facultatifs, les négations et les contraintes non reconnues.",
                    "اقتراح يحتاج إلى مراجعة: صحح الحاجات الاختيارية والنفي والقيود غير المعروفة.",
                    "Check this draft, especially optional needs, negations and unrecognized constraints."))
    draft = ctx.get(S, "combine_draft") or {}
    generation = ctx.get(S, "combine_form_generation") or 0
    prefix = f"combine_form_{generation}_"
    with st.expander(msg("Analyser mes besoins","تحليل حاجاتي","Analyse my needs"), expanded=True):
        st.caption(msg("Besoins et contraintes de la séance. Les fonctions proposées ne sont pas encore validées pour chaque technologie.",
                       "حاجات وقيود الحصة. لم يتم التحقق بعد من الوظائف المقترحة لكل تقنية.",
                       "Session needs and constraints. Proposed functions are not yet validated for each technology."))
        with st.form(f"a5_real_context_{generation}"):
            required=st.multiselect(msg("Besoins obligatoires","الحاجات الإلزامية","Required needs"),list(FUNCTION_LABELS),default=draft.get("required", []),format_func=fn,key=prefix+"required")
            optional=st.multiselect(msg("Besoins facultatifs","الحاجات الاختيارية","Optional needs"),list(FUNCTION_LABELS),default=draft.get("optional", []),format_func=fn,key=prefix+"optional")
            budget=st.number_input(msg("Budget par séance (DH)","ميزانية الحصة (درهم)","Budget per session (MAD)"),min_value=0,max_value=100000,value=draft.get("budget"),step=1,key=prefix+"budget")
            devices=st.number_input(msg("Appareils disponibles simultanément","الأجهزة المتاحة في الوقت نفسه","Simultaneously available devices"),min_value=0,max_value=100,value=draft.get("devices"),step=1,key=prefix+"devices")
            connectivity = st.selectbox(msg("Connexion sur le lieu de pratique","الاتصال في مكان الممارسة","Connectivity at the practice site"), ["offline", "online"], index=0 if draft.get("offline") is True else (1 if draft.get("offline") is False else None), format_func=lambda x: msg("Sans Internet","دون إنترنت","No Internet") if x == "offline" else msg("Internet autorisé","الإنترنت مسموح","Internet allowed"), key=prefix+"offline")
            offline = None if connectivity is None else connectivity == "offline"
            from .exploratory_composition import PLATFORM_FAMILIES
            platform_labels = {"ios":"iPhone / iPad","android":"Android","windows":"Windows",
                               "macos":"macOS","linux":"Linux","web":"Web"}
            platform_choices = [None, *PLATFORM_FAMILIES]
            platform = st.selectbox(msg("Famille des appareils (facultatif)","نوع الأجهزة (اختياري)","Device family (optional)"),
                                    platform_choices, index=platform_choices.index(draft.get("platform")) if draft.get("platform") in platform_choices else 0,
                                    format_func=lambda x: platform_labels[x] if x else msg("Non précisée","غير محدد","Unspecified"),
                                    key=prefix+"platform")
            unsupported=st.checkbox(msg("Autre contrainte non modélisée","قيد آخر غير ممثل","Other unmodelled constraint"),key=prefix+"unsupported")
            st.caption(msg("Confirmez les besoins et les contraintes avant de lancer l’analyse.","أكد الحاجات والقيود قبل التحليل.","Confirm needs and constraints before analysis."))
            submitted=st.form_submit_button(msg("Analyser ma situation","تحليل وضعيتي","Analyse my situation"))
        if submitted:
            if budget is None or devices is None or offline is None:
                st.error(msg("Précisez le budget, les appareils et la connexion.","حدد الميزانية والأجهزة والاتصال.","Specify budget, devices and connectivity."))
            elif not required or set(required)&set(optional):
                st.error(msg("Choisissez au moins un besoin obligatoire, sans doublon facultatif.",
                             "اختر حاجة إلزامية واحدة على الأقل دون تكرار اختياري.",
                             "Choose at least one required need without optional overlap."))
            else:
                ctx.put(S, "combine_draft", {"required":list(required),"optional":list(optional),"budget":budget,"devices":devices,"offline":offline,"unsupported":unsupported,"platform":platform})
                try:
                    result=inspect_documentary_register(path,decision_context(required,optional,int(budget),int(devices),offline,unsupported))
                except (OSError,ValueError,RuntimeError,SQLiteError,KeyError,TypeError):
                    st.error(msg("Analyse indisponible : preuves non vérifiables.","التحليل غير متاح: الأدلة غير قابلة للتحقق.","Analysis unavailable: evidence cannot be verified."))
                else:
                    if not unsupported:
                        from .exploratory_composition import explore, compose
                        options = explore(required, optional, offline, int(budget), int(devices), request, lang=lang, platform=platform)
                        st.subheader(msg("Pistes de composition à vérifier","مسارات تركيب للتحقق","Composition leads to verify"))
                        st.caption(msg("Pistes documentaires ou lexicales, non validées en situation. Coût réel par séance, capacité simultanée, plateforme, confidentialité et accessibilité restent à vérifier.","مسارات وثائقية أو لفظية غير مثبتة ميدانياً. يجب التحقق من الكلفة الفعلية وعدد الأجهزة والمنصة والخصوصية وإمكانية الوصول.","Documentary or lexical leads, not validated in practice. Session cost, simultaneous capacity, platform, privacy and accessibility remain to be checked."))
                        combination = compose(options, required, optional, platform=platform)
                        def show_group(group, key):
                            if group["tools"]:
                                family = platform_labels.get(group["platform_family"], msg("Non documentée","غير موثق","Undocumented"))
                                st.caption(msg("Famille de distribution repérée (compatibilité réelle à vérifier)","نوع التوزيع المرصود (يجب التحقق من التوافق الفعلي)","Listed distribution family (verify actual compatibility)") + ": " + family)
                            for tool in group["tools"]:
                                st.write(tool["name"] + " — " + ", ".join(fn(x) for x in tool["roles"]))
                                st.caption("; ".join(fn(role) + ": " + (msg("usage associé dans la documentation","استخدام مرتبط في الوثائق","related use in documentation") if evidence == "documentary" else msg("indice lexical","مؤشر لفظي","lexical lead")) for role, evidence in tool["role_evidence"].items()))
                                if tool.get("role_cues", {}).get("F03"):
                                    st.caption(msg("Indice explicite de test ou diagnostic ; protocole scolaire à vérifier.","مؤشر صريح لاختبار أو تشخيص؛ يجب التحقق من البروتوكول المدرسي.","Explicit test or diagnostic cue; verify the school protocol."))
                                if tool.get("context_scope") == "conditioning_adaptation":
                                    st.caption(msg("Outil de condition physique : adaptation à l’APS et à la classe nécessaire.","أداة للياقة البدنية تحتاج إلى تكييف مع النشاط والقسم.","Fitness tool: adapt to the sport and class."))
                                for role, q in tool.get("role_qualifications", {}).items():
                                    labels = {
                                        "free_scope": msg("Gratuité annoncée pour un usage limité, pas pour la séance entière","مجانية معلنة لاستخدام محدود، وليست للحصة كاملة","Free limited use advertised, not the entire session"),
                                        "paid_plan_trial": msg("Abonnement ou essai annoncé","اشتراك أو فترة تجريبية معلنة","Subscription or trial advertised"),
                                        "unknown": msg("Coût de la fonction à vérifier","يجب التحقق من كلفة الوظيفة","Function cost to verify"),
                                    }
                                    fit = {"specific": msg("fonction annoncée","وظيفة معلنة","advertised function"),
                                           "indirect": msg("usage indirect, à adapter","استخدام غير مباشر يحتاج إلى تكييف","indirect use; adaptation needed"),
                                           "unknown": msg("lien fonctionnel à vérifier","يجب التحقق من الصلة الوظيفية","functional link to verify")}
                                    if q.get("source"):
                                        st.caption(fn(role) + " — " + labels[q["cost"]] + " · " + fit[q["fit"]] + " · " + q["observed_on"])
                                        st.link_button(msg("Preuve de la fonction et du tarif","دليل الوظيفة والتسعير","Function and pricing evidence"), q["source"], key=f"role_evidence_{key}_{tool['id']}_{role}")
                                if tool.get("price_label"):
                                    st.caption(msg("Prix affiché par la source (pas le coût de séance)","سعر المصدر وليس كلفة الحصة","Source price, not session cost") + ": " + tool["price_label"])
                                if tool.get("platforms"):
                                    st.caption(msg("Plateformes annoncées","المنصات المعلنة","Listed platforms") + ": " + ", ".join(tool["platforms"]))
                                if tool.get("offline_announced"):
                                    st.caption(msg("Hors ligne annoncé, à vérifier","العمل دون إنترنت معلن ويحتاج للتحقق","Offline use advertised; verify"))
                                st.link_button(msg("Source documentaire","المصدر الوثائقي","Documentary source"), tool["source_url"], key=f"composition_{key}_{tool['id']}")
                            for field, title in (("missing", msg("Besoins obligatoires sans piste","حاجات إلزامية دون مسار","Required needs without leads")), ("missing_optional", msg("Besoins facultatifs sans piste","حاجات اختيارية دون مسار","Optional needs without leads"))):
                                if group[field]:
                                    st.caption(title + ": " + ", ".join(fn(x) for x in group[field]))
                        if combination["tools"]:
                            st.write(msg("Composition exploratoire proposée","تركيب استكشافي مقترح","Suggested exploratory combination"))
                            show_group(combination, "primary")
                            for index, alternative in enumerate(combination["alternatives"]):
                                with st.expander(msg("Alternative","بديل","Alternative") + f" {index+1}"):
                                    show_group(alternative, f"alt_{index}")
                        else:
                            st.warning(msg("Aucune piste compatible avec les filtres documentaires.","لا توجد مسارات توافق المرشحات الوثائقية.","No lead passes the documentary filters."))
                            show_group(combination, "empty")
                        for option in options:
                            st.write(fn(option["function"]))
                            for tool in option["tools"][:3]:
                                st.write(tool["name"])
                                q = tool.get("role_qualification", {})
                                if q.get("source"):
                                    st.caption(msg("Conditions de la fonction à vérifier","شروط الوظيفة تحتاج إلى تحقق","Function conditions to verify"))
                                    st.link_button(msg("Preuve de la fonction et du tarif","دليل الوظيفة والتسعير","Function and pricing evidence"), q["source"], key=f"role_option_{option['function']}_{tool['id']}")
                                st.link_button(msg("Source documentaire","المصدر الوثائقي","Documentary source"), tool["source_url"], key=f"composition_source_{option['function']}_{tool['id']}")
                            if not option["tools"]:
                                st.caption(msg("Aucune piste directe identifiée pour ce besoin.","لم يتم تحديد مسار مباشر لهذه الحاجة.","No direct lead identified for this need."))
                            if option.get("conditional_tools"):
                                with st.expander(msg("Pistes indirectes — hors composition diagnostique","مسارات غير مباشرة — خارج التركيب التشخيصي","Indirect leads — outside diagnostic composition")):
                                    st.caption(msg("Le suivi ou la notation ne démontre pas une fonction diagnostique.","التتبع أو التنقيط لا يثبت وظيفة تشخيصية.","Tracking or grading does not establish a diagnostic function."))
                                    for tool in option["conditional_tools"][:3]:
                                        st.write(tool["name"])
                                        st.link_button(msg("Source documentaire","المصدر الوثائقي","Documentary source"), tool["source_url"], key=f"conditional_{option['function']}_{tool['id']}")
                    st.warning(msg("Aucune recommandation opérationnelle validée","لا توجد توصية تشغيلية مثبتة","No validated operational recommendation"))
                    st.caption(msg("Couverture non évaluée : preuves contextuelles, identité et correspondances fonctionnelles à établir.",
                                   "لم يتم تقييم التغطية: يجب إثبات الأدلة السياقية والهوية وتطابق الوظائف.",
                                   "Coverage not assessed: contextual evidence, identity and function mapping remain to be established."))
                    st.write(msg("Besoins restant à documenter","الحاجات التي تتطلب توثيقا","Needs still to document")+": "+", ".join(fn(x) for x in result["required"]))
                    if unsupported:
                        st.info(msg("Contrainte non modélisée : aucune sélection possible.","قيد غير ممثل: لا يمكن الاختيار.","Unmodelled constraint: no selection possible."))
    with st.expander(msg("Explorer un exemple fictif — relais","استكشاف مثال افتراضي — التتابع","Explore a fictional example — relay")):
        st.warning(msg("Exemple fictif uniquement, aucun outil réel ni conseil d'achat.",
                       "مثال افتراضي فقط، لا أدوات حقيقية أو نصائح شراء.",
                       "Fictional example only, no real tools or purchase advice."))
        st.caption(msg("Trois besoins obligatoires, un appareil, sans Internet, budget fictif 0 DH.",
                       "ثلاث حاجات إلزامية، جهاز واحد، دون إنترنت، ميزانية افتراضية صفر درهم.",
                       "Three required needs, one device, no Internet, fictional budget MAD 0."))
        if st.button(msg("Lancer la simulation","تشغيل المحاكاة","Run simulation"),key="a5_demo"):
            context=demonstration_context()
            result=solve_fixture(context,demonstration_pool())
            if result["status"]!="COMPLETE_FIXTURE_SET":
                st.error(msg("Simulation sans solution complète.","المحاكاة دون حل كامل.","Simulation has no complete solution."))
                return
            st.success(msg("Configuration fictive complète","منظومة افتراضية كاملة","Complete fictional configuration"))
            for key,title in (("best_individual",msg("Outil unique","أداة واحدة","Single tool")),
                              ("simple_pair",msg("Deux outils maximum","أداتان على الأكثر","Up to two tools")),
                              ("selected",msg("Écosystème fictif","منظومة افتراضية","Fictional ecosystem"))):
                value=result[key]
                st.write(f"{title} : {len(value['covered_required'])}/{len(context['required'])}")
            for tool, roles in result["selected"]["roles"].items():
                st.write(msg("Outil fictif","أداة افتراضية","Fictional tool")+" "+tool+" : "+", ".join(fn(x) for x in roles))
            st.caption(msg("Résultat algorithmique, pas une preuve d'efficacité pédagogique.",
                           "نتيجة خوارزمية وليست دليلا على الفعالية التربوية.",
                           "Algorithmic result, not evidence of pedagogical effectiveness."))


def render_internal_review(path, lang, leads):
    """Separate restricted view; disabled in all existing deployments by default."""
    import os
    import streamlit as st
    from sqlite3 import Error as SQLiteError
    from .experimental_real_admission import load_operator_review_config, evaluate_operator_review
    def reset_confirmation():
        st.session_state.pop("a5_internal_confirmation_pin", None)
        st.session_state.pop("a5_internal_context", None)
    if os.environ.get("ACPA_EXPERIMENTAL_INTERNAL_REVIEW")!="1":
        reset_confirmation()
        return
    def msg(fr,ar,en):
        return {"fr":fr,"ar":ar,"en":en}.get(lang,fr)
    def fn(code):
        return msg(*FUNCTION_LABELS[code])
    with st.expander(msg("Configuration réelle — revue interne","منظومة حقيقية — مراجعة داخلية","Real configuration — internal review")):
        st.warning(msg("Usage interne uniquement. Ne constitue pas une validation scientifique externe.",
                       "للاستخدام الداخلي فقط. لا يمثل مصادقة علمية خارجية.",
                       "Internal use only. Not external scientific validation."))
        try:
            config=load_operator_review_config()
        except (OSError,ValueError,TypeError,KeyError):
            reset_confirmation()
            st.warning(msg("Configuration interne absente ou non vérifiable.","التهيئة الداخلية غائبة أو غير قابلة للتحقق.","Internal configuration missing or unverifiable."))
            return
        if config is None:
            reset_confirmation()
            return
        # Bind consent to the exact externally pinned dossier, including context and manifest.
        pin=os.environ["ACPA_EXPERIMENTAL_REVIEW_CONFIG_SHA256"]
        if st.session_state.get("a5_internal_confirmation_pin")!=pin:
            reset_confirmation()
            st.session_state["a5_internal_confirmation_pin"]=pin
        scenario=config["scenario"]; context=config["context"]
        test_only=scenario["id"].startswith("TEST_ONLY")
        if test_only:
            st.warning(msg("Dossier synthétique de test — aucune admission réelle.","ملف اختبار اصطناعي — لا قبول حقيقي.","Synthetic test dossier — no real admission."))
        for k,title in (("id",msg("Scénario","السيناريو","Scenario")),("platform",msg("Plateforme","المنصة","Platform")),
                        ("setting",msg("Cadre","السياق","Setting")),("data_policy",msg("Politique de données","سياسة البيانات","Data policy"))):
            st.text(title+": "+scenario[k])
        st.text(msg("Besoins obligatoires","الحاجات الإلزامية","Required needs")+": "+", ".join(fn(x) for x in context["required"]))
        st.text(msg("Besoins facultatifs","الحاجات الاختيارية","Optional needs")+": "+(", ".join(fn(x) for x in context["optional"]) or "—"))
        st.text(msg("Budget (DH) / période","الميزانية (درهم) / الفترة","Budget (MAD) / period")+f": {context['budget_mad']} / {context['period']}")
        st.text(msg("Appareils simultanés","الأجهزة المتزامنة","Simultaneous devices")+f": {context['devices']}")
        st.text(msg("Hors ligne exigé","العمل دون إنترنت مطلوب","Offline required")+": "+(msg("Oui","نعم","Yes") if context["offline"] else msg("Non","لا","No")))
        if context["unsupported_requirements"]:
            st.text(msg("Exigences non modélisées","متطلبات غير ممثلة","Unmodelled requirements")+": "+", ".join(context["unsupported_requirements"]))
        confirmed=st.checkbox(msg("Ce contexte correspond à la situation examinée","هذا السياق يطابق الحالة المدروسة","This context matches the situation under review"),key="a5_internal_context")
        if not st.button(msg("Évaluer la configuration interne","تقييم المنظومة الداخلية","Evaluate internal configuration"),key="a5_internal_evaluate",disabled=not confirmed):
            return
        try:
            result=evaluate_operator_review(path,config)
        except (OSError,ValueError,RuntimeError,SQLiteError,KeyError,TypeError):
            st.warning(msg("Abstention : dossier interne non vérifiable.","امتناع: الملف الداخلي غير قابل للتحقق.","Abstention: internal dossier unverifiable."))
            return
        count_label=msg("Candidats de test","مرشحو الاختبار","Test candidates") if test_only else msg("Technologies admises en interne","تقنيات مقبولة داخليا","Internally admitted technologies")
        st.write(count_label+f" : {result['admitted']}")
        selected=result["selected"]
        if result["status"]!="COMPLETE_INTERNAL_CONFIGURATION" or selected is None:
            st.warning(msg("Abstention : aucune configuration complète admise.","امتناع: لا توجد منظومة كاملة مقبولة.","Abstention: no complete admitted configuration."))
            labels={
                "NO_APPROVED_MANIFEST":msg("Dossier approuvé absent","الملف المعتمد غائب","No approved dossier"),
                "APPROVED_DIGEST_MISMATCH":msg("Empreinte du dossier incorrecte","بصمة الملف غير مطابقة","Dossier digest mismatch"),
                "NO_ADMISSIBLE_REAL_CANDIDATE":msg("Aucun candidat admissible","لا يوجد مرشح مقبول","No admissible candidate"),
                "NO_COMPLETE_SET":msg("Couverture obligatoire incomplète","التغطية الإلزامية غير مكتملة","Required coverage incomplete"),
                "UNSUPPORTED_REQUIREMENT":msg("Exigence non modélisée","متطلب غير ممثل","Unmodelled requirement"),
                "INCOMPLETE_SEARCH":msg("Recherche incomplète","بحث غير مكتمل","Incomplete search"),
            }
            st.caption(labels.get(result["status"],msg("Décision non concluante","قرار غير حاسم","Inconclusive decision")))
            return
        if test_only:
            st.success(msg("Configuration de test complète — résultat synthétique","منظومة اختبار كاملة — نتيجة اصطناعية","Complete test configuration — synthetic result"))
        else:
            st.success(msg("Configuration admise pour ce contexte interne","منظومة مقبولة لهذا السياق الداخلي","Configuration admitted for this internal context"))
        names={r["id"]:r["name"] for r in leads}
        for i,key in enumerate(selected["ids"],1):
            name=(msg("Candidat de test","مرشح اختبار","Test candidate")+f" {i}") if test_only else names.get(key,key)+" ["+key+"]"
            st.text(name+" : "+", ".join(fn(x) for x in selected["roles"][key]))
        st.text(msg("Couverture obligatoire","التغطية الإلزامية","Required coverage")+f" : {len(selected['covered_required'])}/{len(context['required'])}")
        st.text(msg("Couverture facultative","التغطية الاختيارية","Optional coverage")+f" : {len(selected['covered_optional'])}/{len(context['optional'])}")
        cost_label=msg("Coût fictif (DH)","كلفة افتراضية (درهم)","Synthetic cost (MAD)") if test_only else msg("Coût total documenté (DH)","الكلفة الإجمالية الموثقة (درهم)","Documented total cost (MAD)")
        st.text(cost_label+f" : {selected['cost_mad']}")
        st.caption(msg("Validité limitée au dossier, aux variantes et au contexte approuvés. Aucun effet pédagogique démontré.",
                       "الصلاحية محصورة في الملف والنسخ والسياق المعتمد. لم تثبت فعالية تربوية.",
                       "Validity limited to the approved dossier, variants and context. No demonstrated pedagogical effect."))
