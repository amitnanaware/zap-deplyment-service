from flask import Blueprint, request, jsonify
from app.service import DeploymentService

bp = Blueprint('deployments', __name__)

@bp.route('/deployments', methods=['GET'])
def list_deployments():
    """
    List deployments with optional filtering by service and status.
    Example: GET /deployments?service=billing-api&status=failed
    """
    service = request.args.get('service')
    status = request.args.get('status')
    
    try:
        deployments = DeploymentService.get_deployments(service=service, status=status)
        return jsonify(deployments), 200
    except Exception as e:
        return jsonify({"error": "Failed to retrieve deployments", "details": str(e)}), 500

@bp.route('/deployments/<deployment_id>', methods=['GET'])
def get_deployment(deployment_id):
    """
    Retrieve details of a single deployment.
    Example: GET /deployments/deploy_123
    """
    try:
        deployment = DeploymentService.get_deployment_by_id(deployment_id)
        if not deployment:
            return jsonify({"error": f"Deployment with ID '{deployment_id}' not found"}), 404
        return jsonify(deployment), 200
    except Exception as e:
        return jsonify({"error": "Failed to retrieve deployment", "details": str(e)}), 500

@bp.route('/deployments', methods=['POST'])
def create_deployment():
    """
    Ingest a new deployment event.
    Example: POST /deployments
    Body: {
      "id": "deploy_123",
      "service": "billing-api",
      "status": "failed",
      "duration": 320,
      "timestamp": "2025-04-28T14:32:00Z",
      "commit_sha": "abc123"
    }
    """
    data = request.get_json()
    if not data:
        return jsonify({"error": "Invalid request, JSON body is required"}), 400
        
    try:
        created = DeploymentService.create_deployment(data)
        return jsonify(created), 201
    except ValueError as e:
        # Client input validation error
        return jsonify({"error": "Validation error", "message": str(e)}), 400
    except Exception as e:
        return jsonify({"error": "Internal server error", "details": str(e)}), 500
