def test_cart_operations(client, admin_user, regular_user):
  # Login as user
  res = client.post("/users/login", json={"username": "user", "password": "password"})
  token = res.get_json()["access_token"]

  # Add product first (admin)
  res_admin = client.post("/users/login", json={"username": "admin", "password": "password"})
  admin_token = res_admin.get_json()["access_token"]
  res = client.post("/products/", json={"name": "Phone", "price": 500},
                    headers={"Authorization": f"Bearer {admin_token}"})
  product_id = res.get_json()["id"]

  # Add to cart
  res = client.post("/cart/add", json={"product_id": product_id, "quantity": 2},
                    headers={"Authorization": f"Bearer {token}"})
  assert res.status_code == 200
  assert len(res.get_json()) == 1

  # View cart
  res = client.get("/cart/", headers={"Authorization": f"Bearer {token}"})
  assert res.status_code == 200
  assert res.get_json()[0]["quantity"] == 2

  # Remove item
  item_id = res.get_json()[0]["id"]
  res = client.delete(f"/cart/item/{item_id}", headers={"Authorization": f"Bearer {token}"})
  assert res.status_code == 200
