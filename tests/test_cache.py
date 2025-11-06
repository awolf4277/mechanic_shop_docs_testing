def test_cached_top_mechanics(client):
    first = client.get("/mechanics/top")
    second = client.get("/mechanics/top")
    assert first.status_code == 200 and second.status_code == 200
