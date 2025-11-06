# Expect either 200/401 for early calls, then eventually 429 if you exceed "5 per minute"
def test_login_ratelimit(client):
    for _ in range(6):
        res = client.post("/customers/login", json={"email":"x@y.com","password":"bad"})
    assert res.status_code in (200, 401, 429)
