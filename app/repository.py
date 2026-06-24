from app.database import get_db

class DeploymentRepository:
    @staticmethod
    def get_all(service=None, status=None):
        db = get_db()
        query = "SELECT id, service, status, duration, timestamp, commit_sha FROM deployments"
        conditions = []
        params = []
        
        if service:
            conditions.append("service = ?")
            params.append(service)
            
        if status:
            conditions.append("status = ?")
            params.append(status)
            
        if conditions:
            query += " WHERE " + " AND ".join(conditions)
            
        # Order by timestamp descending by default for better presentation
        query += " ORDER BY timestamp DESC"
        
        cursor = db.execute(query, params)
        rows = cursor.fetchall()
        
        return [dict(row) for row in rows]

    @staticmethod
    def get_by_id(deployment_id):
        db = get_db()
        query = "SELECT id, service, status, duration, timestamp, commit_sha FROM deployments WHERE id = ?"
        cursor = db.execute(query, (deployment_id,))
        row = cursor.fetchone()
        
        if row:
            return dict(row)
        return None

    @staticmethod
    def create(deployment):
        db = get_db()
        query = """
            INSERT INTO deployments (id, service, status, duration, timestamp, commit_sha)
            VALUES (?, ?, ?, ?, ?, ?)
        """
        db.execute(
            query,
            (
                deployment['id'],
                deployment['service'],
                deployment['status'],
                deployment['duration'],
                deployment['timestamp'],
                deployment['commit_sha']
            )
        )
        db.commit()
        return deployment

    @staticmethod
    def create_many(deployments):
        db = get_db()
        query = """
            INSERT OR IGNORE INTO deployments (id, service, status, duration, timestamp, commit_sha)
            VALUES (?, ?, ?, ?, ?, ?)
        """
        params = [
            (
                d['id'],
                d['service'],
                d['status'],
                d['duration'],
                d['timestamp'],
                d['commit_sha']
            )
            for d in deployments
        ]
        db.executemany(query, params)
        db.commit()

    @staticmethod
    def count():
        db = get_db()
        cursor = db.execute("SELECT COUNT(*) as cnt FROM deployments")
        row = cursor.fetchone()
        return row['cnt'] if row else 0
