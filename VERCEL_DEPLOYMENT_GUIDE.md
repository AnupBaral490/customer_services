# Deploying Django Cleaning Services to Vercel

This guide walks through deploying your Django application to Vercel, a serverless platform.

## Prerequisites

- Vercel account (sign up at https://vercel.com)
- GitHub/GitLab/Bitbucket account with your code pushed
- PostgreSQL database (free tier available)

## Step 1: Prepare Your Repository

1. Make sure all changes are committed to git:
```bash
git add .
git commit -m "Prepare for Vercel deployment"
git push
```

2. The following files have been added for Vercel:
   - `vercel.json` - Build configuration
   - `build.sh` - Build script
   - `.vercelignore` - Files to exclude
   - Updated `requirements.txt` with production dependencies

## Step 2: Set Up PostgreSQL Database

Vercel doesn't include a built-in database, so you'll use Vercel Postgres or an external provider.

### Option A: Vercel Postgres (Recommended)

1. Go to your Vercel dashboard
2. Click on "Storage" in the sidebar
3. Click "Create Database" and select "Postgres"
4. Create a new database
5. Copy the connection string (it will be in the format `postgresql://...`)
6. This will be used in Step 4

### Option B: External PostgreSQL Provider

Popular free tier options:
- **Supabase** (https://supabase.com) - 500 MB free
- **Railway** (https://railway.app) - $5/month free credits
- **ElephantSQL** (https://www.elephantsql.com) - Free tier available

## Step 3: Create Vercel Project

1. Go to https://vercel.com/dashboard
2. Click "Add New" → "Project"
3. Import your Git repository
4. Select the repository where your Django code is
5. Click "Import"

## Step 4: Configure Environment Variables

In the Vercel project settings:

1. Go to "Settings" → "Environment Variables"
2. Add these variables:

```
SECRET_KEY: <generate a new secure key>
DEBUG: False
ALLOWED_HOSTS: yourdomain.vercel.app,www.yourdomain.com
DATABASE_URL: <paste PostgreSQL connection string from Step 2>
EMAIL_HOST_USER: your-email@gmail.com
EMAIL_HOST_PASSWORD: <Gmail app password>
BUSINESS_NAME: Your Business Name
BUSINESS_PHONE: +61 2 1234 5678
BUSINESS_EMAIL: business@example.com
BUSINESS_ADDRESS: Your Address
WHATSAPP_NUMBER: 61412345678
SITE_URL: https://yourdomain.vercel.app
```

### Generate a New SECRET_KEY

Run this in Python:
```python
from django.core.management.utils import get_random_secret_key
print(get_random_secret_key())
```

Or use this command:
```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

## Step 5: Deploy

1. Push your changes to your Git repository
2. Vercel will automatically detect the push and start building
3. Monitor the deployment in the "Deployments" tab
4. Once successful, your app will be live at the URL provided

## Step 6: Run Initial Setup

After deployment, run migrations and create a superuser:

1. Go to Vercel dashboard
2. Click on your project
3. Go to "Deployment" and select the latest deployment
4. Click the "..." menu and select "View Function Logs"

Alternatively, use the Vercel CLI:

```bash
npm i -g vercel
vercel env pull
python config/manage.py migrate
python config/manage.py createsuperuser
```

## Post-Deployment Configuration

### 1. Update Django Admin

Once deployed, visit:
```
https://yourdomain.vercel.app/admin/
```

Log in with the superuser account and:
- Add your services
- Configure business settings
- Set up testimonials

### 2. Email Configuration

The app uses Gmail SMTP. For better delivery:

1. Create a dedicated Gmail account
2. Enable "Less secure app access" or use an App Password
3. Update the `EMAIL_HOST_USER` and `EMAIL_HOST_PASSWORD` environment variables

### 3. Static Files

WhiteNoise is configured to serve static files. If you have issues:

1. Run `python manage.py collectstatic --noinput`
2. Push to Git
3. Redeploy

### 4. Media Files

For user uploads, consider:
- **Vercel Blob Storage** - Recommended
- **AWS S3** - Industry standard
- **Cloudinary** - Easy image hosting

Add a storage backend in `settings.py` as needed.

## Troubleshooting

### Build Fails

Check the Vercel build logs:
1. Go to "Deployments"
2. Click the failed deployment
3. Check the logs for specific errors

Common issues:
- Missing environment variables → Add to Settings → Environment Variables
- Database URL invalid → Verify the connection string
- Port conflicts → Ensure no hardcoded ports in settings

### Database Errors

If migrations fail:

1. Connect to your database directly
2. Verify it's running
3. Check `DATABASE_URL` is correct
4. Run migrations manually via Vercel CLI:
```bash
vercel env pull
python config/manage.py migrate
```

### Static Files Not Loading

1. Ensure `STATIC_URL = '/static/'` in settings
2. Run `python manage.py collectstatic --noinput`
3. Verify `.vercelignore` doesn't exclude `static/`
4. Clear Vercel cache and redeploy

### Emails Not Sending

1. Verify `EMAIL_HOST_USER` and `EMAIL_HOST_PASSWORD` are correct
2. Check Gmail account allows "Less secure apps"
3. Use an App Password instead of regular password
4. See `GMAIL_DELIVERY_FIX.md` for detailed email troubleshooting

## Performance Optimization

1. **Enable caching**:
```python
# Add to settings.py
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.locmem.LocMemCache',
    }
}
```

2. **Compress assets**:
```bash
pip install django-compressor
# Add to INSTALLED_APPS and settings
```

3. **Use a CDN** for static files:
- Vercel automatically uses their CDN
- Or integrate with Cloudflare

## Scaling

As your site grows:

1. **Database**: Upgrade from free tier to production Postgres
2. **Storage**: Add object storage (S3, Blob) for media
3. **Emails**: Consider SendGrid or Mailgun for reliability
4. **Analytics**: Add Vercel Analytics or Google Analytics

## Custom Domain

1. Go to "Settings" → "Domains"
2. Add your custom domain
3. Update DNS records per Vercel's instructions
4. Update `ALLOWED_HOSTS` and `SITE_URL` environment variables

## Useful Links

- Vercel Django Guide: https://vercel.com/guides/deploying-django-with-vercel
- Django Deployment: https://docs.djangoproject.com/en/4.2/howto/deployment/
- PostgreSQL: https://www.postgresql.org/
- WhiteNoise: http://whitenoise.evans.io/

## Support

For issues:
- Check Vercel logs: https://vercel.com/dashboard/[project]/deployments
- Django docs: https://docs.djangoproject.com/
- Create an issue on GitHub/GitLab

---

**Last Updated**: December 2026
