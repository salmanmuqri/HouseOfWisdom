#!/usr/bin/env python3
"""
Terminal command to create a new admin account
Usage: python create_admin.py
"""

import sys
import getpass
from database import get_db_connection
from models import Admin
import hashlib

def main():
    print("🔐 HouseOfWisdom - Create New Admin")
    print("=" * 50)
    
    # Get current admin credentials for authentication
    print("\n📋 First, authenticate with your existing admin account:")
    current_username = input("Your username: ").strip()
    current_password = getpass.getpass("Your password: ")
    
    # Authenticate current admin
    current_admin = Admin.authenticate(current_username, current_password)
    if not current_admin:
        print("❌ Authentication failed! Invalid credentials.")
        sys.exit(1)
    
    print(f"✅ Authenticated as: {current_admin.name}")
    print("\n👤 Now create the new admin account:")
    
    # Get new admin details
    new_username = input("New admin username: ").strip()
    if not new_username:
        print("❌ Username cannot be empty!")
        sys.exit(1)
    
    new_password = getpass.getpass("New admin password: ")
    if len(new_password) < 6:
        print("❌ Password must be at least 6 characters long!")
        sys.exit(1)
    
    new_name = input("New admin full name: ").strip()
    if not new_name:
        print("❌ Name cannot be empty!")
        sys.exit(1)
    
    # Create the admin
    if Admin.create_admin(new_username, new_password, new_name, current_admin.id):
        print(f"✅ Admin '{new_name}' created successfully!")
        print(f"   Username: {new_username}")
        print(f"   They can now log in to the system.")
    else:
        print("❌ Failed to create admin. Username might already exist.")
        sys.exit(1)

if __name__ == "__main__":
    main()