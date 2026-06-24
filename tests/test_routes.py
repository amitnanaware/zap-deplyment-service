import json

def test_healthcheck(client):
    response = client.get('/')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['status'] == 'healthy'
    assert data['service'] == 'zap-deployment-service'

def test_empty_deployments(client, db):
    response = client.get('/deployments')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert len(data) == 0

def test_create_and_get_deployment(client, db):
    # 1. Create a deployment
    payload = {
        "id": "deploy_test_1",
        "service": "billing-api",
        "status": "failed",
        "duration": 320,
        "timestamp": "2025-04-28T14:32:00Z",
        "commit_sha": "abc123"
    }
    
    response = client.post('/deployments', 
                           data=json.dumps(payload),
                           content_type='application/json')
    assert response.status_code == 201
    created_data = json.loads(response.data)
    assert created_data['id'] == "deploy_test_1"
    
    # 2. Get the deployment by ID
    response = client.get('/deployments/deploy_test_1')
    assert response.status_code == 200
    get_data = json.loads(response.data)
    assert get_data['service'] == "billing-api"
    assert get_data['status'] == "failed"
    assert get_data['duration'] == 320
    assert get_data['commit_sha'] == "abc123"

def test_get_nonexistent_deployment(client, db):
    response = client.get('/deployments/deploy_missing')
    assert response.status_code == 404
    data = json.loads(response.data)
    assert "not found" in data['error']

def test_create_deployment_validation(client, db):
    # Missing service
    payload = {
        "id": "deploy_test_invalid",
        "status": "success",
        "duration": 120,
        "timestamp": "2025-04-28T14:32:00Z",
        "commit_sha": "abc123"
    }
    response = client.post('/deployments', 
                           data=json.dumps(payload),
                           content_type='application/json')
    assert response.status_code == 400
    assert "Missing required field: service" in json.loads(response.data)['message']

    # Incorrect duration type
    payload = {
        "id": "deploy_test_invalid",
        "service": "billing-api",
        "status": "success",
        "duration": "one hundred",
        "timestamp": "2025-04-28T14:32:00Z",
        "commit_sha": "abc123"
    }
    response = client.post('/deployments', 
                           data=json.dumps(payload),
                           content_type='application/json')
    assert response.status_code == 400
    assert "Duration must be a non-negative integer" in json.loads(response.data)['message']

def test_filtering_by_service_and_status(client, db):
    # Insert multiple deployments
    deployments = [
        {"id": "d1", "service": "billing-api", "status": "success", "duration": 100, "timestamp": "2026-06-20T10:00:00Z", "commit_sha": "sha1"},
        {"id": "d2", "service": "billing-api", "status": "failed", "duration": 120, "timestamp": "2026-06-21T10:00:00Z", "commit_sha": "sha2"},
        {"id": "d3", "service": "auth-service", "status": "success", "duration": 80, "timestamp": "2026-06-22T10:00:00Z", "commit_sha": "sha3"},
        {"id": "d4", "service": "auth-service", "status": "success", "duration": 90, "timestamp": "2026-06-23T10:00:00Z", "commit_sha": "sha4"}
    ]
    
    for d in deployments:
        client.post('/deployments', data=json.dumps(d), content_type='application/json')
        
    # Filter by service 'billing-api'
    response = client.get('/deployments?service=billing-api')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert len(data) == 2
    assert all(x['service'] == 'billing-api' for x in data)
    
    # Filter by status 'success'
    response = client.get('/deployments?status=success')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert len(data) == 3
    assert all(x['status'] == 'success' for x in data)
    
    # Filter by both service 'auth-service' and status 'success'
    response = client.get('/deployments?service=auth-service&status=success')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert len(data) == 2
    assert all(x['service'] == 'auth-service' and x['status'] == 'success' for x in data)
    
    # Filter by both with no matches
    response = client.get('/deployments?service=auth-service&status=failed')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert len(data) == 0
