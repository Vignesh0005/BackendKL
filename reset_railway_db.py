#!/usr/bin/env python3
"""
Railway Database Reset Script
This script resets the database and creates a fresh admin user
"""

import os
import sys
from pathlib import Path

# Add the app directory to Python path and set up environment
app_path = os.path.join(os.path.dirname(__file__), 'app')
sys.path.insert(0, app_path)
os.chdir(app_path)

# Import after setting up the path
from database import engine, get_db
from models import Base, AdminUser
from auth import get_password_hash

def reset_database():
    """Reset the database and create fresh tables"""
    print("🗄️ Resetting Railway database...")
    
    try:
        # Drop all tables
        print("📋 Dropping existing tables...")
        Base.metadata.drop_all(bind=engine)
        print("✅ All tables dropped successfully")
        
        # Create fresh tables
        print("📋 Creating fresh tables...")
        Base.metadata.create_all(bind=engine)
        print("✅ Fresh tables created successfully")
        
        return True
    except Exception as e:
        print(f"❌ Error resetting database: {e}")
        return False

def create_admin_user():
    """Create a fresh admin user"""
    print("👤 Creating fresh admin user...")
    
    try:
        db = next(get_db())
        
        # Get admin credentials from environment or use defaults
        admin_username = os.getenv("ADMIN_USERNAME", "admin")
        admin_password = os.getenv("ADMIN_PASSWORD", "admin123")
        
        print(f"📝 Admin username: {admin_username}")
        print(f"📝 Admin password: {admin_password}")
        
        # Create admin user
        hashed_password = get_password_hash(admin_password)
        admin_user = AdminUser(username=admin_username, hashed_password=hashed_password)
        
        db.add(admin_user)
        db.commit()
        db.refresh(admin_user)
        
        print(f"✅ Admin user '{admin_username}' created successfully with ID: {admin_user.id}")
        db.close()
        
        return True
    except Exception as e:
        print(f"❌ Error creating admin user: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Main database reset process"""
    print("🚂 Railway Database Reset")
    print("=" * 40)
    
    # Check if we're in the right directory
    if not Path("app").exists():
        print("❌ Please run this script from the backend directory")
        sys.exit(1)
    
    # Reset database
    if not reset_database():
        print("❌ Database reset failed")
        sys.exit(1)
    
    # Create admin user
    if not create_admin_user():
        print("❌ Admin user creation failed")
        sys.exit(1)
    
    print("\n🎉 Database reset completed successfully!")
    print("\n📋 What was done:")
    print("   • All existing tables dropped")
    print("   • Fresh tables created")
    print("   • New admin user created")
    print("\n🔑 Admin credentials:")
    print(f"   • Username: {os.getenv('ADMIN_USERNAME', 'admin')}")
    print(f"   • Password: {os.getenv('ADMIN_PASSWORD', 'admin123')}")
    print("\n💡 Next steps:")
    print("   • Test admin login at /login")
    print("   • Create employees through admin dashboard")
    print("   • Test employee login at /employee-login")

if __name__ == "__main__":
    main()
