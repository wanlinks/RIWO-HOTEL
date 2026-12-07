from app import app, init_db
from waitress import serve
init_db()
serve(app, host='0.0.0.0', port=5000)
