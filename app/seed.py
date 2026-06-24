import random
from datetime import datetime, timedelta, timezone

SERVICES = [
    "billing-api",
    "auth-service",
    "frontend-dashboard",
    "payment-gateway",
    "notification-worker",
    "data-analytics-pipeline",
    "search-indexer"
]

STATUSES = ["success", "failed", "running", "queued", "cancelled"]

def generate_mock_deployments(count=40):
    deployments = []
    
    base_time = datetime.now(tz=timezone.utc)  # Use current UTC time as the base for realistic timestamps
    
    # Generate mock commits
    hex_chars = "0123456789abcdef"
    
    # Let's generate a list of events
    for i in range(count):
        # Unique ID
        deploy_id = f"deploy_{100 + i}"
        
        # Pick service and status
        # Success should be the most common status to make it realistic
        service = random.choice(SERVICES)
        status = random.choices(STATUSES, weights=[0.70, 0.15, 0.05, 0.05, 0.05], k=1)[0]
        
        # Duration: success/failed typically have durations, running/queued/cancelled might be shorter/longer
        if status in ["queued", "running"]:
            duration = 0
        else:
            duration = random.randint(45, 600)
            
        # Timestamp: spread out over the last 30 days
        days_ago = random.randint(0, 30)
        hours_ago = random.randint(0, 23)
        minutes_ago = random.randint(0, 59)
        event_time = base_time - timedelta(days=days_ago, hours=hours_ago, minutes=minutes_ago)
        timestamp_str = event_time.strftime("%Y-%m-%dT%H:%M:%SZ")
        
        # Commit SHA
        commit_sha = "".join(random.choice(hex_chars) for _ in range(6))
        
        deployments.append({
            "id": deploy_id,
            "service": service,
            "status": status,
            "duration": duration,
            "timestamp": timestamp_str,
            "commit_sha": commit_sha
        })
        
    # Sort deployments by timestamp descending
    deployments.sort(key=lambda x: x["timestamp"], reverse=True)
    return deployments

def seed_database(force=False):
    from app.repository import DeploymentRepository
    
    # Only seed if database is empty or force=True
    if DeploymentRepository.count() == 0 or force:
        mock_data = generate_mock_deployments(40)
        DeploymentRepository.create_many(mock_data)
        print(f"Successfully seeded {len(mock_data)} deployment events.")
    else:
        print("Database already contains data. Skipping seeding.")
