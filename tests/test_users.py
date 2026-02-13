def test_register_login_me(client):
  # Register
  res = client.post("/users/register", json={
      "username": "alice",
      "email": "alice@test.com",
      "password": "secret"
  })
  assert res.status_code == 201
  data = res.get_json()
  assert data["username"] == "alice"

  # Login
  res = client.post("/users/login", json={
      "username": "alice",
      "password": "secret"
  })
  assert res.status_code == 200
  token = res.get_json()["access_token"]
  assert token

  # Get current user
  res = client.get("/users/me", headers={"Authorization": f"Bearer {token}"})
  assert res.status_code == 200
  assert res.get_json()["username"] == "alice"
