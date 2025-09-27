#!/usr/bin/env python3
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from backend.app import create_app

if __name__ == '__main__':
    app = create_app()
    
    print("🌾 KhetSaathi Pro Starting...")
    print("📍 URL: http://localhost:5000")
    print("🔑 Demo: demo@farmer.com / demo123")
    
    app.run(host='0.0.0.0', port=5000, debug=True)
