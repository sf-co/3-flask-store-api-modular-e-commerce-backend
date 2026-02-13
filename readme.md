# Flask Store API – Modular E-Commerce Backend

```
Flask Store API is a modular RESTful backend built with Flask for managing users, products, carts, and orders in an e-commerce platform. The application supports user authentication with JWT, secure password handling, and full CRUD operations for products, shopping carts, and orders. It provides a clean and organized API structure with Flask-RESTX, offering versioned endpoints and Swagger documentation for easy integration with frontend applications.

The project leverages SQLAlchemy ORM for relational database management, Marshmallow for data serialization and validation, and Flask-Migrate for database migrations. With SQLite as the default database, the system is easily configurable for other databases in production. Flask Store API demonstrates scalable architecture for building production-ready e-commerce backends with secure authentication, modular blueprints, and JSON-based REST APIs. Flask, Flask-RESTX, Flask-SQLAlchemy, Flask-JWT-Extended, Flask-Marshmallow, SQLite, Python, JWT Authentication, REST API, Swagger Documentation

```

# Git

```
echo "# 3-flask-store-api-modular-e-commerce-backend" >> README.md
git init
git add README.md
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/sf-co/3-flask-store-api-modular-e-commerce-backend.git
git push -u origin main

```

# Setup

```
python -m venv venv

venv\Scripts\activate
source venv/bin/activate

python --version
pip --version

C:\py\flask\venv\Scripts\python.exe -m pip install --upgrade pip

pip install flask
flask --version

pip freeze > requirements.txt
pip install -r requirements.txt

python app.py
$env:PYTHONPATH="C:\py\flask\store"
pytest -v

```
