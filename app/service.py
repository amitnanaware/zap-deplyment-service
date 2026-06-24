from app.repository import DeploymentRepository

class DeploymentService:
    @staticmethod
    def get_deployments(service=None, status=None):
        """
        Retrieves all deployments, optionally filtered by service and status.
        """
        # Clean inputs if necessary
        if service:
            service = service.strip()
        if status:
            status = status.strip().lower()
            
        return DeploymentRepository.get_all(service=service, status=status)

    @staticmethod
    def get_deployment_by_id(deployment_id):
        """
        Retrieves a single deployment by its unique ID.
        """
        if not deployment_id:
            return None
        return DeploymentRepository.get_by_id(deployment_id.strip())

    @staticmethod
    def create_deployment(deployment_data):
        """
        Validates and creates a new deployment.
        """
        required_fields = ["id", "service", "status", "duration", "timestamp", "commit_sha"]
        
        # Check required fields
        for field in required_fields:
            if field not in deployment_data:
                raise ValueError(f"Missing required field: {field}")
                
        # Validate data types/formats (simple validation)
        if not isinstance(deployment_data["id"], str) or not deployment_data["id"].strip():
            raise ValueError("ID must be a non-empty string")
        if not isinstance(deployment_data["service"], str) or not deployment_data["service"].strip():
            raise ValueError("Service must be a non-empty string")
        if not isinstance(deployment_data["status"], str) or not deployment_data["status"].strip():
            raise ValueError("Status must be a non-empty string")
        if not isinstance(deployment_data["duration"], int) or deployment_data["duration"] < 0:
            raise ValueError("Duration must be a non-negative integer")
        if not isinstance(deployment_data["timestamp"], str) or not deployment_data["timestamp"].strip():
            raise ValueError("Timestamp must be a non-empty string")
        if not isinstance(deployment_data["commit_sha"], str) or not deployment_data["commit_sha"].strip():
            raise ValueError("Commit SHA must be a non-empty string")

        # Check for duplicate ID
        existing = DeploymentRepository.get_by_id(deployment_data["id"])
        if existing:
            raise ValueError(f"Deployment with ID '{deployment_data['id']}' already exists")
            
        return DeploymentRepository.create(deployment_data)
