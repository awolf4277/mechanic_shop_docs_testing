def test_inventory_requires_auth(client):
    res = client.get("/inventory")
    assert res.status_code in (401, 403)
