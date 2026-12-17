#!/bin/bash
set -e

echo "Installing Python dependencies..."
pip install -r requirements.txt

echo "Running Django migrations..."
python config/manage.py migrate

echo "Collecting static files..."
python config/manage.py collectstatic --noinput --clear

echo "Build complete!"
