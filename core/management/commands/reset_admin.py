"""
Django management command to reset admin credentials
Usage: python manage.py reset_admin
"""
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User


class Command(BaseCommand):
    help = 'Reset admin user credentials'

    def handle(self, *args, **options):
        username = 'admin'
        email = 'admin@cleaningservices.com'
        password = 'admin123'

        try:
            user = User.objects.get(username=username)
            user.set_password(password)
            user.save()
            self.stdout.write(
                self.style.SUCCESS(
                    f'✅ Admin password reset successfully!\n'
                    f'   Username: {username}\n'
                    f'   Password: {password}'
                )
            )
        except User.DoesNotExist:
            user = User.objects.create_superuser(
                username=username,
                email=email,
                password=password
            )
            self.stdout.write(
                self.style.SUCCESS(
                    f'✅ Admin user created successfully!\n'
                    f'   Username: {username}\n'
                    f'   Password: {password}'
                )
            )
