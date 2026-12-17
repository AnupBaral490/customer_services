#!/usr/bin/env python
"""
Migration helper script for Vercel deployments.

Run this after deploying to Vercel to set up your database:
    vercel env pull
    python vercel_migrate.py
"""

import os
import django
import sys
from pathlib import Path

# Add config directory to path
sys.path.insert(0, str(Path(__file__).parent / 'config'))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.core.management import call_command

def run_migrations():
    """Run all pending migrations."""
    print("🔄 Running migrations...")
    try:
        call_command('migrate')
        print("✅ Migrations completed successfully!")
    except Exception as e:
        print(f"❌ Migration failed: {e}")
        return False
    return True

def collect_static():
    """Collect static files."""
    print("📦 Collecting static files...")
    try:
        call_command('collectstatic', '--noinput', '--clear')
        print("✅ Static files collected!")
    except Exception as e:
        print(f"❌ Static files collection failed: {e}")
        return False
    return True

def create_superuser_interactive():
    """Interactively create a superuser."""
    print("\n👤 Create superuser account")
    print("Leave blank to skip this step.")
    
    username = input("Username: ").strip()
    if not username:
        print("⏭️  Skipped superuser creation")
        return True
    
    email = input("Email: ").strip()
    
    # Get password
    from getpass import getpass
    password = getpass("Password: ")
    password_confirm = getpass("Confirm password: ")
    
    if password != password_confirm:
        print("❌ Passwords don't match!")
        return False
    
    try:
        from django.contrib.auth.models import User
        User.objects.create_superuser(username, email, password)
        print(f"✅ Superuser '{username}' created!")
        return True
    except Exception as e:
        print(f"❌ Failed to create superuser: {e}")
        return False

def check_database():
    """Verify database connection."""
    print("🔍 Checking database connection...")
    try:
        from django.db import connection
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
        print("✅ Database connection successful!")
        return True
    except Exception as e:
        print(f"❌ Database connection failed: {e}")
        print("   Make sure DATABASE_URL is set correctly in Vercel environment variables")
        return False

def main():
    """Run all setup steps."""
    print("=" * 50)
    print("Vercel Django Migration Helper")
    print("=" * 50)
    
    # Check database
    if not check_database():
        print("\n⚠️  Cannot proceed without database connection.")
        print("   1. Verify DATABASE_URL in Vercel environment variables")
        print("   2. Ensure PostgreSQL database exists")
        sys.exit(1)
    
    print()
    
    # Run migrations
    if not run_migrations():
        sys.exit(1)
    
    print()
    
    # Collect static files
    if not collect_static():
        print("⚠️  Continuing despite static files error...")
    
    print()
    
    # Create superuser
    create_superuser_interactive()
    
    print("\n" + "=" * 50)
    print("✅ Setup Complete!")
    print("=" * 50)
    print("\nNext steps:")
    print("1. Visit your site at https://yourdomain.vercel.app")
    print("2. Log in to admin at https://yourdomain.vercel.app/admin/")
    print("3. Add your services")
    print("4. Configure business information")

if __name__ == '__main__':
    main()
