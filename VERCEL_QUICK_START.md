# Vercel Deployment Quick Start

Deploy your Django cleaning services site to Vercel in 5 minutes.

## ✅ Pre-Deployment Checklist

- [ ] Code committed to Git repository
- [ ] `.env` file configured locally
- [ ] Database migrations tested locally
- [ ] Tests pass locally

## 🚀 5-Minute Setup

### 1. Push to GitHub (1 min)
```bash
git add .
git commit -m "Ready for Vercel deployment"
git push
```

### 2. Create Vercel Project (1 min)
1. Go to https://vercel.com
2. Click "Add New" → "Project"
3. Import your Git repo
4. Click "Import"

### 3. Set Up Database (2 min)
Choose one:

**Vercel Postgres (easiest):**
- In Vercel dashboard → "Storage" → "Create Database"
- Copy connection string

**Or use external:**
- Supabase, Railway, ElephantSQL
- Get your PostgreSQL URL

### 4. Configure Environment Variables (1 min)

In Vercel project → Settings → Environment Variables, add:

```
SECRET_KEY=generate-this-with-python
DEBUG=False
DATABASE_URL=postgresql://user:password@host/db
ALLOWED_HOSTS=*.vercel.app,yourdomain.com
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=gmail-app-password
BUSINESS_NAME=Your Company Name
BUSINESS_EMAIL=contact@example.com
SITE_URL=https://yourdomain.vercel.app
```

**Generate SECRET_KEY:**
```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

### 5. Deploy (Automatic)
✅ Done! Vercel deploys automatically when you push to Git.

## 📊 After Deployment

1. **Check status**: Vercel dashboard → Deployments
2. **Run migrations**:
   ```bash
   vercel env pull
   python config/manage.py migrate
   ```
3. **Create admin user**:
   ```bash
   python config/manage.py createsuperuser
   ```
4. **Visit your site**: `https://yourdomain.vercel.app`
5. **Access admin**: `https://yourdomain.vercel.app/admin/`

## 🔧 Common Issues

| Issue | Solution |
|-------|----------|
| Build fails | Check Vercel logs, verify DATABASE_URL |
| Database error | Ensure PostgreSQL URL is correct |
| Static files missing | Run `collectstatic`, clear Vercel cache |
| Emails not sending | Check EMAIL_HOST_PASSWORD is correct |

## 📚 Full Guide

See `VERCEL_DEPLOYMENT_GUIDE.md` for detailed instructions.

## 🆘 Need Help?

- Vercel Logs: Dashboard → Deployments → Click deployment → View logs
- Django Docs: https://docs.djangoproject.com/
- Vercel Support: https://vercel.com/support
