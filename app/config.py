import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-secret-key')
    DATABASE_PATH = os.environ.get('DATABASE_PATH', 'deployments.db')
    TESTING = False

class DevelopmentConfig(Config):
    DEBUG = True

class TestingConfig(Config):
    DATABASE_PATH = ':memory:'
    TESTING = True
    DEBUG = True

class ProductionConfig(Config):
    DEBUG = False
