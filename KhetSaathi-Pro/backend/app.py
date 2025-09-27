from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from flask_cors import CORS
from datetime import datetime, timedelta
import os
from werkzeug.security import generate_password_hash, check_password_hash

def create_app():
    """Create Flask application with embedded configuration"""
    
    app = Flask(__name__, 
                template_folder='../frontend/templates',
                static_folder='../frontend/static')
    
    # EMBEDDED CONFIGURATION (No external imports needed)
    app.config.update({
        'SECRET_KEY': os.environ.get('SECRET_KEY', 'khetsaathi-pro-secret-key-2025-sih'),
        'DEBUG': os.environ.get('FLASK_ENV', 'development') == 'development',
        'SQLALCHEMY_DATABASE_URI': os.environ.get('DATABASE_URL', 'sqlite:///khetsaathi.db'),
        'DEMO_MODE': True,
        'PERMANENT_SESSION_LIFETIME': timedelta(hours=24),
        'SESSION_COOKIE_HTTPONLY': True
    })
    
    CORS(app)
    
    # Demo data
    DEMO_DATA = {
        'users': {
            'demo@farmer.com': {
                'password': generate_password_hash('demo123'),
                'name': 'Demo Farmer',
                'location': 'Ranchi, Jharkhand'
            }
        },
        'recommendations': [
            {'crop': 'धान (Rice)', 'suitability': 92, 'yield': 2650, 'profit': 58000},
            {'crop': 'मक्का (Maize)', 'suitability': 87, 'yield': 3200, 'profit': 52000}
        ],
        # ... rest of your demo data
    }
    
    @app.route('/')
    def index():
        return render_template('index.html')
    
    @app.route('/fasal-sujhavak')
    def fasal_sujhavak():
        return render_template('modules/fasal_sujhavak.html', 
                             recommendations=DEMO_DATA['recommendations'])
    
    # ... all your other routes
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(host='0.0.0.0', port=5000, debug=True)
