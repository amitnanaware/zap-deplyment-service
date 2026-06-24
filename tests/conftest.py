import pytest
from app import create_app
from app.config import TestingConfig
from app.database import get_db, create_schema

@pytest.fixture
def app():
    # Create the app configured for testing (uses in-memory database)
    app = create_app(TestingConfig)
    return app

@pytest.fixture
def client(app):
    return app.test_client()

@pytest.fixture
def db(app):
    with app.app_context():
        database = get_db()
        # Ensure schema is freshly loaded for tests
        create_schema(database)
        yield database
        # Teardown: connection is closed in teardown context hook automatically
