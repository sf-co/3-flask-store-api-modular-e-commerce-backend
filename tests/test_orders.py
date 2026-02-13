def test_order_checkout(client, admin_user, regular_user):
  # Login as user
  res = client.post("/users/login", json={"username": "user", "password": "password"})
  token = res.get_json()["access_token"]

  # Admin adds product
  admin_res = client.post("/users/login", json={"username": "admin", "password": "password"})
  admin_token = admin_res.get_json()["access_token"]
  res = client.post("/products/", json={"name": "Tablet", "price": 300},
                    headers={"Authorization": f"Bearer {admin_token}"})
  product_id = res.get_json()["id"]

  # Add to cart
  client.post("/cart/add", json={"product_id": product_id, "quantity": 1},
              headers={"Authorization": f"Bearer {token}"})

  # Checkout order
  res = client.post("/orders/", headers={"Authorization": f"Bearer {token}"})
  assert res.status_code == 200
  orders = res.get_json()
  assert orders[0]["items"][0]["product"]["name"] == "Tablet"

  # View orders
  res = client.get("/orders/", headers={"Authorization": f"Bearer {token}"})
  assert res.status_code == 200
  assert len(res.get_json()) == 1
