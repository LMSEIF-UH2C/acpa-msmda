import unittest

from acpa_msmda.exploratory_composition import explore

def test_exploratory_constraints():
    def fake(query):
        return {"matches": [
            {"id":"a","name":"A","source_url":"https://example.org","matched_terms":["evaluation"],"offline_hint":True},
            {"id":"b","name":"B","source_url":"https://example.org","matched_terms":["evaluation"],"offline_hint":False},
            {"id":"c","name":"C","source_url":"https://example.org","matched_terms":["evaluation"],"offline_hint":True,"device":True},
        ]}
    rows = explore(["F03"], ["F13"], True, 0, 1, recommender=fake)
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
        self.assertEqual(result["missing"], [])
        self.assertTrue(all(tool["source_url"].startswith("https://") for tool in result["tools"]))
