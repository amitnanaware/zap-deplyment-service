import os
from flask import Flask, jsonify
from flask_cors import CORS
from app.config import DevelopmentConfig, TestingConfig, ProductionConfig
from app.database import init_db
from app.routes import bp as deployments_blueprint

def create_app(config_class=None):
    app = Flask(__name__)
    
    # Load configuration
    if config_class is None:
        env = os.environ.get('FLASK_ENV', 'development')
        if env == 'testing':
            config_class = TestingConfig
        elif env == 'production':
            config_class = ProductionConfig
        else:
            config_class = DevelopmentConfig
            
    app.config.from_object(config_class)
    
    # Enable CORS
    CORS(app)
    
    # Initialize SQLite Database (creates tables if they don't exist)
    init_db(app)
            
    # Register API blueprints
    app.register_blueprint(deployments_blueprint, url_prefix='')
    
    # Base URL health check/root endpoint
    @app.route('/', methods=['GET'])
    def root():
        return jsonify({
            "service": "zap-deployment-service",
            "status": "healthy",
            "version": "1.0.0",
            "endpoints": {
                "list_deployments": "GET /deployments",
                "get_deployment": "GET /deployments/<id>",
                "create_deployment": "POST /deployments"
            }
        }), 200

    return app
