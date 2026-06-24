import sqlite3
from flask import g, current_app

def get_db():
    if 'db' not in g:
        # Connect to SQLite database
        database_path = current_app.config['DATABASE_PATH']
        g.db = sqlite3.connect(
            database_path,
            detect_types=sqlite3.PARSE_DECLTYPES
        )
        # Enable returning rows as dictionaries
        g.db.row_factory = sqlite3.Row
        
    return g.db

def close_db(e=None):
    db = g.pop('db', None)
    if db is not None:
        db.close()

def init_db(app):
    # Register close_db teardown function
    app.teardown_appcontext(close_db)
    
    # Initialize the database schema
    with app.app_context():
        db = get_db()
        create_schema(db)

def create_schema(db):
    schema = """
    CREATE TABLE IF NOT EXISTS deployments (
        id TEXT PRIMARY KEY,
        service TEXT NOT NULL,
        status TEXT NOT NULL,
        duration INTEGER NOT NULL,
        timestamp TEXT NOT NULL,
        commit_sha TEXT NOT NULL
    );
    CREATE INDEX IF NOT EXISTS idx_deployments_service ON deployments(service);
    CREATE INDEX IF NOT EXISTS idx_deployments_status ON deployments(status);
    """
    db.executescript(schema)
    db.commit()
