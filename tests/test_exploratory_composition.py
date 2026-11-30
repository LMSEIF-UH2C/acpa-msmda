import unittest

from acpa_msmda.exploratory_composition import explore

def test_exploratory_constraints():
    def fake(query):
        return {"matches": [
            {"id":"a","name":"Fitness Test A","source_url":"https://example.org","matched_terms":["evaluation"],"offline_hint":True},
            {"id":"b","name":"Fitness Test B","source_url":"https://example.org","matched_terms":["evaluation"],"offline_hint":False},
            {"id":"c","name":"Fitness Test C","source_url":"https://example.org","matched_terms":["evaluation"],"offline_hint":True,"device":True},
        ]}
    rows = explore(["F03"], ["F13"], True, 0, 1, recommender=fake, loader=lambda: [])
    assert [x["id"] for x in rows[0]["tools"]] == ["a"]
    assert rows[1]["tools"] == []
    assert explore(["F03"], [], False, 0, 0, recommender=fake)[0]["tools"] == []

def test_compose_prefers_shared_tool_and_required_needs():
    from acpa_msmda.exploratory_composition import compose
    a = {"id":"a","name":"A"}
    b = {"id":"b","name":"B"}
    rows = [{"function":"F03","tools":[a,b]}, {"function":"F05","tools":[b]}]
    result = compose(rows, ["F03","F05"], [])
    assert [x["id"] for x in result["tools"]] == ["b"]
    assert result["missing"] == []
    assert compose(rows, ["F13"], [])["missing"] == ["F13"]


class CompositionRegression(unittest.TestCase):
    def test_constraints(self):
        test_exploratory_constraints()

    def test_combination(self):
        test_compose_prefers_shared_tool_and_required_needs()

    def test_real_catalogue_online(self):
        from acpa_msmda.exploratory_composition import compose
        rows = explore(["F03", "F05", "F10"], [], False, 0, 30)
        self.assertTrue(all(row["tools"] for row in rows), rows)
        result = compose(rows, ["F03", "F05", "F10"], [])
        self.assertTrue(result["tools"])
        self.assertFalse(set(result["missing"]) & {"F05", "F10"})
        self.assertTrue(all(t["role_cues"].get("F03") for t in result["tools"] if "F03" in t["roles"]))
        self.assertTrue(all(tool["source_url"].startswith("https://") for tool in result["tools"]))

    def test_real_user_scenario_and_languages(self):
        import json
        from acpa_msmda.exploratory_composition import compose
        required = ["F03", "F05", "F10"]
        optional = ["F06", "F04", "F02", "F01"]
        for lang in ("fr", "ar", "en"):
            rows = explore(required, optional, False, 0, 30, lang=lang)
            result = compose(rows, required, optional)
            print("COMPOSITION_REAL", lang, json.dumps(result, ensure_ascii=False))
            self.assertTrue(result["tools"], rows)
            self.assertFalse(set(result["missing"]) & {"F05", "F10"}, rows)
            for group in [result, *result["alternatives"]]:
                self.assertTrue(all(t["role_cues"].get("F03") for t in group["tools"] if "F03" in t["roles"]))
            self.assertTrue(all(not t["session_cost_verified"] for t in result["tools"]))
            self.assertEqual(len({t["id"] for t in result["tools"]}), len(result["tools"]))
            from acpa_msmda.exploratory_composition import platform_families
            for group in [result, *result["alternatives"]]:
                if len(group["tools"]) > 1:
                    self.assertTrue(all(group["platform_family"] in platform_families(t) for t in group["tools"]))
        for offline, budget, devices in ((True, 0, 1), (False, 50, 1), (False, 0, 0)):
            result = compose(explore(required, optional, offline, budget, devices), required, optional)
            print("COMPOSITION_CONSTRAINTS", offline, budget, devices, json.dumps(result, ensure_ascii=False))
            if offline:
                self.assertTrue(all(t["offline_announced"] for t in result["tools"]))
            if not devices:
                self.assertFalse(result["tools"])
                self.assertEqual(set(result["missing"]), set(required))

    def test_explicit_functions_and_cost_uncertainty(self):
        data = [{"id":"x","name":"First aid","source_url":"https://example.org/aid","uses":["first aid"],"evidence_status":"OFFICIAL_SOURCE_FEATURES_ONLY","store":{"price":"Gratuit","platforms":["iOS"]}},
                {"id":"y","name":"Quiz","source_url":"https://example.org/quiz","store":{"price":"Payant"}},
                {"id":"z","name":"Class messaging","source_url":"https://example.org/msg","store":{"uses_internet":True}}]
        rows = explore(["F11","F12","F13"], [], False, 0, 1, loader=lambda:data)
        self.assertEqual([len(r["tools"]) for r in rows], [1,0,1])
        self.assertEqual(rows[2]["tools"][0]["evidence"], "documentary")
        self.assertFalse(rows[2]["tools"][0]["session_cost_verified"])
        self.assertFalse(any(r["tools"] for r in explore(["F11","F12","F13"], [], True, 0, 1, loader=lambda:data)))

    def test_fourth_tool_only_for_missing_required_role(self):
        from acpa_msmda.exploratory_composition import compose
        roles = ["F01","F02","F03","F04"]
        rows = [{"function":role,"tools":[{"id":role,"name":role,"platforms":["Android"]}]} for role in roles]
        result = compose(rows, roles, [])
        self.assertEqual(len(result["tools"]), 4)
        self.assertEqual(result["missing"], [])
        self.assertEqual(len(compose(rows, roles[:3], roles[3:])["tools"]), 3)

    def test_platform_filter_and_mixed_group_refusal(self):
        from acpa_msmda.exploratory_composition import compose
        ios = {"id":"i","name":"I","platforms":["iPhone"]}
        android = {"id":"a","name":"A","platforms":["Android"]}
        rows = [{"function":"F03","tools":[ios]}, {"function":"F05","tools":[android]}]
        result = compose(rows, ["F03","F05"], [])
        self.assertEqual(len(result["tools"]), 1)
        self.assertEqual(len(result["missing"]), 1)
        selected = compose(rows, ["F03","F05"], [], platform="ios")
        self.assertEqual([t["id"] for t in selected["tools"]], ["i"])
        self.assertEqual(selected["missing"], ["F05"])
        self.assertFalse(selected["platform_compatibility_verified"])

    def test_real_ios_android_single_device(self):
        import json
        from acpa_msmda.exploratory_composition import compose, platform_families
        required, optional = ["F03","F05","F10"], ["F06","F04","F02","F01"]
        for platform in ("ios","android"):
            for offline in (False, True):
                rows = explore(required, optional, offline, 0, 1, platform=platform)
                result = compose(rows, required, optional, platform=platform)
                print("COMPOSITION_PLATFORM", platform, offline, json.dumps(result, ensure_ascii=False))
                self.assertTrue(all(platform in platform_families(t) for t in result["tools"]))
                self.assertFalse(result["platform_compatibility_verified"])
                if offline:
                    self.assertTrue(all(t["offline_announced"] for t in result["tools"]))

    def test_role_cost_exact_identity_and_zero_budget(self):
        from acpa_msmda.exploratory_composition import compose
        from acpa_msmda.exploratory_role_evidence import role_evidence
        coach = {"id":"coach","name":"CoachNow","source_url":"https://apps.apple.com/ma/app/coachnow/id596598472","matched_terms":["video"],"store":{"price":"Gratuit","platforms":["iOS"]}}
        unknown = {"id":"unknown","name":"Other Coach","source_url":"https://example.org/id596598472","matched_terms":["video"],"store":{"price":"Gratuit","platforms":["iOS"]}}
        self.assertEqual(role_evidence(unknown["source_url"],"F04")["cost"],"unknown")
        self.assertEqual(role_evidence(coach["source_url"],"F04")["cost"],"paid_plan_trial")
        def rec(query):
            return {"matches":[coach,unknown]}
        self.assertEqual([x["id"] for x in explore(["F04"],[],False,0,1,recommender=rec)[0]["tools"]],["unknown"])
        options = explore(["F04"],[],False,50,1,recommender=rec)
        self.assertEqual({x["id"] for x in options[0]["tools"]},{"coach","unknown"})
        self.assertTrue(all(not x["session_cost_verified"] for x in options[0]["tools"]))
        self.assertIn("F04",compose(options,["F04"],[])["tools"][0]["role_qualifications"])

    def test_distinct_role_cost_and_fit_not_session_validation(self):
        from acpa_msmda.exploratory_composition import compose
        from acpa_msmda.exploratory_role_evidence import role_evidence
        alpha = {"id":"alpha","name":"Alpha Progression","source_url":"https://apps.apple.com/fr/app/alpha/id1462277793","matched_terms":["evaluation","mesure"],"store":{"price":"Gratuit","platforms":["iOS"]}}
        self.assertEqual(role_evidence(alpha["source_url"],"F03")["fit"],"indirect")
        self.assertEqual(role_evidence(alpha["source_url"],"F10")["cost"],"free_scope")
        rows = explore(["F03","F10"],[],False,0,30,recommender=lambda q:{"matches":[alpha]})
        group = compose(rows,["F03","F10"],[])
        self.assertEqual(group["missing"],["F03"])
        self.assertEqual(rows[0]["conditional_tools"][0]["role_qualification"]["cost"],"unknown")
        self.assertEqual(group["tools"][0]["role_qualifications"]["F10"]["cost"],"free_scope")
        self.assertFalse(group["tools"][0]["session_cost_verified"])
        self.assertFalse(group["tools"][0]["device_capacity_verified"])

    def test_contextual_scope_generic_and_declared_sport(self):
        from acpa_msmda.exploratory_composition import compose
        def tool(id, name, terms):
            return {"id":id,"name":name,"source_url":"https://example.org/"+id,
                    "matched_terms":terms,"offline_hint":True,"store":{"platforms":["iOS"]}}
        kite = tool("kite","Progression: Kitesurfing Coach",["mesure","video"])
        ball = tool("ball","Football Tactic Board",["evaluation","tactique"])
        generic = tool("generic","Fitness Test",["mesure","evaluation"])
        rec = lambda q:{"matches":[kite,ball,generic]}
        for req in ("", "relais, collège", "basketball"):
            rows = explore(["F03"],[],False,0,30,req,recommender=rec)
            self.assertEqual([x["id"] for x in rows[0]["tools"]],["generic"])
        self.assertIn("kite",[x["id"] for x in explore(["F03"],[],False,0,1,"kitesurfing",recommender=rec)[0]["conditional_tools"]])
        self.assertIn("ball",[x["id"] for x in explore(["F03"],[],False,0,1,"football",recommender=rec)[0]["conditional_tools"]])
        self.assertFalse(compose(explore(["F03"],[],False,0,30,recommender=rec),["F03"],[])["missing"])

    def test_diagnostic_not_equivalent_to_gradebook(self):
        def tool(id,name):
            return {"id":id,"name":name,"source_url":"https://example.org/"+id,
                    "matched_terms":["evaluation","mesure"],"store":{"platforms":["iOS"]}}
        grade = tool("grade","Teacher Grade Book")
        diagnostic = tool("test","Fitness Test")
        rec = lambda q:{"matches":[grade,diagnostic]}
        rows = explore(["F03","F10"],[],False,0,30,recommender=rec)
        self.assertEqual([x["id"] for x in rows[0]["tools"]],["test"])
        self.assertEqual([x["id"] for x in rows[0]["conditional_tools"]],["grade"])
        self.assertEqual(rows[1]["tools"][0]["id"],"grade")
        self.assertTrue(all(not x["session_cost_verified"] for row in rows for x in row["tools"]))

    def test_onform_paid_teacher_plan(self):
        from acpa_msmda.exploratory_role_evidence import role_evidence
        onform = {"id":"onform","name":"Onform","source_url":"https://apps.apple.com/ma/app/onform-video-analysis-app/id1490334045",
                  "matched_terms":["video"],"store":{"platforms":["iOS"]}}
        self.assertEqual(role_evidence(onform["source_url"],"F04")["cost"],"paid_plan_trial")
        self.assertFalse(explore(["F04"],[],False,0,30,recommender=lambda q:{"matches":[onform]})[0]["tools"])
        self.assertTrue(explore(["F04"],[],False,50,30,recommender=lambda q:{"matches":[onform]})[0]["tools"])

    def test_diagnostic_explicit_catalogue_fallback_and_honest_abstention(self):
        from acpa_msmda.exploratory_composition import compose
        log = {"id":"log","name":"Grade Book","source_url":"https://example.org/log",
               "matched_terms":["evaluation"],"store":{"platforms":["iOS"]}}
        test = {"id":"beep","name":"Beep Test","source_url":"https://example.org/beep",
                "store":{"platforms":["iOS"]}}
        rec = lambda q:{"matches":[log]}
        rows = explore(["F03","F10"],[],False,0,30,recommender=rec,loader=lambda:[test])
        self.assertEqual([x["id"] for x in rows[0]["tools"]],["beep"])
        self.assertEqual([x["id"] for x in rows[0]["conditional_tools"]],["log"])
        group = compose(rows,["F03","F10"],[])
        self.assertFalse(group["missing"])
        self.assertTrue(all(x["role_cues"]["F03"] for x in group["tools"] if "F03" in x["roles"]))
        rows = explore(["F03","F10"],[],False,0,30,recommender=rec,loader=lambda:[])
        self.assertEqual(compose(rows,["F03","F10"],[])["missing"],["F03"])

    def test_diagnostic_fallback_respects_catalogue_eligibility(self):
        def fixture(id, scores):
            return {"id":id,"name":"Beep Test "+id,"source_url":"https://example.org/"+id,
                    "offline_hint":True,"criteria_scores":scores,"store":{"platforms":["iOS"]}}
        excluded = fixture("outside", {"C13":"SO"})
        online_only = fixture("online", {"C13":10,"C6":1.0})
        allowed = fixture("ok", {"C13":10,"C6":10})
        rows = explore(["F03"],[],True,0,1,recommender=lambda q:{"matches":[]},
                       loader=lambda:[excluded,online_only,allowed])
        self.assertEqual([x["id"] for x in rows[0]["tools"]],["ok"])
