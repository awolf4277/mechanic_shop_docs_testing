from http import HTTPStatus as H

def auth_header(token): return {"Authorization": f"Bearer {token}"}

def test_inventory_crud_flow(client):
    # login to get token
    login = client.post("/customers/login", json={"email":"demo@shop.com","password":"demo"})
    assert login.status_code in (200, 201)
    token = login.get_json()["access_token"]

    # create
    create = client.post("/inventory", json={"sku":"ABC123","name":"Brake Pad","qty":10}, headers=auth_header(token))
    assert create.status_code in (200, 201)
    item_id = create.get_json()["id"]

    # list
    lst = client.get("/inventory", headers=auth_header(token))
    assert lst.status_code == H.OK
    assert any(i["id"] == item_id for i in lst.get_json())

    # update
    upd = client.put(f"/inventory/{item_id}", json={"qty":12}, headers=auth_header(token))
    assert upd.status_code in (200, 204)

    # delete
    dele = client.delete(f"/inventory/{item_id}", headers=auth_header(token))
    assert dele.status_code in (200, 204)
