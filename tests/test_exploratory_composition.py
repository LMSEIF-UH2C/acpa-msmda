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
