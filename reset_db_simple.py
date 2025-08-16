#!/usr/bin/env python3
"""
Simple Railway Database Reset
Run this directly on Railway to reset the database
"""

import os
import sys
from pathlib import Path

# Navigate to app directory
os.chdir('app')

# Import modules
from database import engine, get_db
from models import Base, AdminUser
from auth import get_password_hash

def reset_railway_db():
    """Reset Railway database and create fresh admin"""
    print("🗄️ Resetting Railway database...")
    
    try:
        # Drop all tables
        print("📋 Dropping existing tables...")
        Base.metadata.drop_all(bind=engine)
        print("✅ All tables dropped")
        
        # Create fresh tables
        print("📋 Creating fresh tables...")
        Base.metadata.create_all(bind=engine)
        print("✅ Fresh tables created")
        
        # Create admin user
        print("👤 Creating admin user...")
        db = next(get_db())
        
        admin_username = os.getenv("ADMIN_USERNAME", "admin")
        admin_password = os.getenv("ADMIN_PASSWORD", "admin123")
        
        hashed_password = get_password_hash(admin_password)
        admin_user = AdminUser(username=admin_username, hashed_password=hashed_password)
        
        db.add(admin_user)
        db.commit()
        db.refresh(admin_user)
        db.close()
        
        print(f"✅ Admin user '{admin_username}' created")
        print(f"🔑 Password: {admin_password}")
        
        print("\n🎉 Database reset completed!")
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    reset_railway_db()
