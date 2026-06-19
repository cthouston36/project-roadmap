from app import create_app
from app.extensions import db


class TestConfig:
    TESTING = True
    SECRET_KEY = "test"
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
    SQLALCHEMY_TRACK_MODIFICATIONS = False


def test_dashboard_loads():
    app = create_app(TestConfig)
    with app.app_context():
        db.create_all()

    client = app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert b"Shop Roadmap" in response.data
