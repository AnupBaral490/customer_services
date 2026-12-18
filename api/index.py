import sys
import os
from pathlib import Path

# Add the project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))
sys.path.insert(0, str(project_root / 'config'))

# Configure Django settings before importing Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

import django
django.setup()

from django.core.wsgi import get_wsgi_application
from django.http import HttpResponse
import io

# Get the WSGI application
application = get_wsgi_application()

def handler(request):
    """
    Vercel serverless handler that wraps Django WSGI
    """
    try:
        # Build the environ dict from Vercel request
        environ = {
            'REQUEST_METHOD': request.get('method', 'GET'),
            'SCRIPT_NAME': '',
            'PATH_INFO': request.get('path', '/'),
            'QUERY_STRING': request.get('query', ''),
            'CONTENT_TYPE': request.get('headers', {}).get('content-type', ''),
            'CONTENT_LENGTH': request.get('headers', {}).get('content-length', ''),
            'SERVER_NAME': 'vercel.com',
            'SERVER_PORT': '443',
            'SERVER_PROTOCOL': 'HTTP/1.1',
            'wsgi.version': (1, 0),
            'wsgi.url_scheme': 'https',
            'wsgi.input': io.BytesIO(request.get('body', b'').encode() if isinstance(request.get('body', b''), str) else request.get('body', b'')),
            'wsgi.errors': sys.stderr,
            'wsgi.multithread': True,
            'wsgi.multiprocess': False,
            'wsgi.run_once': False,
        }
        
        # Add headers to environ
        for key, value in request.get('headers', {}).items():
            key = key.upper().replace('-', '_')
            if key not in ('CONTENT_TYPE', 'CONTENT_LENGTH'):
                environ[f'HTTP_{key}'] = value
        
        # Capture response
        response_data = []
        response_status = None
        response_headers = []
        
        def start_response(status, headers, exc_info=None):
            nonlocal response_status, response_headers
            response_status = status
            response_headers = headers
            return response_data.append
        
        # Call Django WSGI app
        app_iter = application(environ, start_response)
        response_data.extend(app_iter)
        
        # Build response
        status_code = int(response_status.split(' ')[0])
        body = b''.join(response_data)
        
        return {
            'statusCode': status_code,
            'headers': dict(response_headers),
            'body': body.decode() if isinstance(body, bytes) else body,
        }
    except Exception as e:
        import traceback
        return {
            'statusCode': 500,
            'headers': {'Content-Type': 'text/plain'},
            'body': f'Error: {str(e)}\n\n{traceback.format_exc()}',
        }
