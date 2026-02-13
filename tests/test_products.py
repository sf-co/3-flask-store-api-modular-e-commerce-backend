def get_jwt(client, username, password):
  res = client.post("/users/login", json={"username": username, "password": password})
  return res.get_json()["access_token"]

def test_product_crud(client, admin_user, regular_user):
  # Create product as admin
  token = get_jwt(client, "admin", "password")
  res = client.post("/products/", json={"name": "Laptop", "price": 1200},
                    headers={"Authorization": f"Bearer {token}"})
  assert res.status_code == 201
  product_id = res.get_json()["id"]

  # Get products
  res = client.get("/products/")
  data = res.get_json()
  assert len(data["products"]) == 1

  # Update product
  res = client.put(f"/products/{product_id}", json={"price": 1000},
                    headers={"Authorization": f"Bearer {token}"})
  assert res.status_code == 200
  assert res.get_json()["price"] == 1000

  # Delete product
  res = client.delete(f"/products/{product_id}", headers={"Authorization": f"Bearer {token}"})
  assert res.status_code == 200
