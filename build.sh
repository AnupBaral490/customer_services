#!/bin/bash
set -e

# Install system dependencies for Pillow
apt-get update
apt-get install -y libjpeg-dev zlib1g-dev

# Install Python dependencies
pip install -r requirements.txt

# Collect static files
python config/manage.py collectstatic --noinput

# Run migrations
python config/manage.py migrate
