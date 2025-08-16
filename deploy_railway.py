#!/usr/bin/env python3
"""
Railway Deployment Helper Script
This script helps prepare your backend for Railway deployment
"""

import os
import sys
from pathlib import Path

def check_railway_requirements():
    """Check if all Railway requirements are met"""
    print("🚀 Checking Railway deployment requirements...")
    
    # Check if we're in the backend directory
    if not Path("app").exists():
        print("❌ Please run this script from the backend directory")
        return False
    
    # Check if requirements-railway.txt exists
    if not Path("requirements-railway.txt").exists():
        print("❌ requirements-railway.txt not found")
        return False
    
    # Check if railway.json exists
    if not Path("railway.json").exists():
        print("❌ railway.json not found")
        return False
    
    print("✅ All Railway files found")
    return True

def check_environment_variables():
    """Check required environment variables"""
    print("\n🔧 Checking environment variables...")
    
    required_vars = [
        "ADMIN_USERNAME", 
        "ADMIN_PASSWORD",
        "ALLOWED_ORIGINS",
        "JWT_SECRET_KEY"
    ]
    
    missing_vars = []
    for var in required_vars:
        if not os.getenv(var):
            missing_vars.append(var)
    
    if missing_vars:
        print(f"❌ Missing environment variables: {', '.join(missing_vars)}")
        print("💡 Set these in your Railway dashboard")
        return False
    else:
        print("✅ All required environment variables are set")
        return True

def generate_railway_env_template():
    """Generate Railway environment variables template"""
    print("\n📝 Railway Environment Variables Template:")
    print("=" * 50)
    print("Copy these to your Railway dashboard:")
    print()
    
    template = """# Admin credentials
ADMIN_USERNAME=admin
ADMIN_PASSWORD=your_secure_password_here

# CORS origins (your frontend domain)
ALLOWED_ORIGINS=https://your-domain.com,https://www.your-domain.com

# JWT Secret (generate a secure random string)
JWT_SECRET_KEY=your_secure_jwt_secret_key_here

# Upload directory (Railway will handle this)
UPLOAD_DIR=/tmp/uploads

# Note: Using SQLite (no DATABASE_URL needed)
# SQLite database will be created automatically at /tmp/kodelaunch.db"""
    
    print(template)
    print("=" * 50)

def main():
    """Main deployment check"""
    print("🚂 Railway Deployment Helper")
    print("=" * 40)
    
    # Check requirements
    if not check_railway_requirements():
        sys.exit(1)
    
    # Check environment variables
    check_environment_variables()
    
    # Generate template
    generate_railway_env_template()
    
    print("\n🎯 Next Steps:")
    print("1. Push your code to GitHub")
    print("2. Connect Railway to your repository")
    print("3. Set environment variables in Railway dashboard")
    print("4. Deploy automatically")
    print("5. Use the Railway URL in your frontend .env file")
    
    print("\n📚 For detailed instructions, see: RAILWAY_DEPLOYMENT.md")

if __name__ == "__main__":
    main()
