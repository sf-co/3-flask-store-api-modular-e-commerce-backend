import pytest
from app import create_app, db
from app.models import User, Product

@pytest.fixture
def app():
  app = create_app()
  app.config.update({
    "TESTING": True,
    "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
    "JWT_SECRET_KEY": "test-secret-key"
  })

  with app.app_context():
    db.create_all()
    yield app
    db.session.remove()
    db.drop_all()

@pytest.fixture
def client(app):
  return app.test_client()

@pytest.fixture
def admin_user(app):
  from app.models import User
  user = User(username="admin", email="admin@test.com", role="admin")
  user.set_password("password")
  db.session.add(user)
  db.session.commit()
  return user

@pytest.fixture
def regular_user(app):
  from app.models import User
  user = User(username="user", email="user@test.com", role="user")
  user.set_password("password")
  db.session.add(user)
  db.session.commit()
  return user
