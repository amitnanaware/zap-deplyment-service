import os
from app import create_app

app = create_app()

if __name__ == '__main__':
    # Allow port configuration via environment variable, defaulting to 5000
    port = int(os.environ.get('PORT', 5000))
    host = os.environ.get('HOST', '0.0.0.0')
    app.run(host=host, port=port)
