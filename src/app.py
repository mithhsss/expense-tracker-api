from flask import Flask
from src.routes import expenses_bp

def create_app():
    app = Flask(__name__)
    app.register_blueprint(expenses_bp)
    
    @app.route('/')
    def index():
        return {"name": "Expense Tracker API", "version": "1.0.0"}
        
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(host='0.0.0.0', port=5000, debug=True)
