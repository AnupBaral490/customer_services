#!/usr/bin/env python
"""
Reset admin user credentials
Run from project root: python reset_admin.py
"""
import os
import sys
import django

# Add config to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'config'))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth.models import User

# Create or update admin user
username = 'admin'
email = 'admin@cleaningservices.com'
password = 'admin123'

try:
    user = User.objects.get(username=username)
    user.set_password(password)
    user.save()
    print(f"✅ Admin password reset successfully!")
except User.DoesNotExist:
    user = User.objects.create_superuser(username=username, email=email, password=password)
    print(f"✅ Admin user created successfully!")

print(f"\n📋 Admin Credentials:")
print(f"   Username: {username}")
print(f"   Password: {password}")
print(f"   Email: {email}")
print(f"\n🔗 Access admin panel at: /admin/")
