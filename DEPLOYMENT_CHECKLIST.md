# ✅ Vercel Deployment Checklist

Use this checklist to deploy your Django cleaning services site to Vercel.

---

## 📋 Pre-Deployment (Do Before Pushing)

- [ ] All code committed to Git
- [ ] No uncommitted changes (`git status` shows clean)
- [ ] `.env` file is configured locally
- [ ] Database migrations created (`manage.py makemigrations`)
- [ ] Migrations tested locally (`manage.py migrate`)
- [ ] Collect static files locally (`manage.py collectstatic`)
- [ ] All tests pass (if you have tests)
- [ ] No debug print statements left in code
- [ ] `DEBUG=False` configuration verified in `settings.py`
- [ ] Email configuration tested (optional)

**Commands to verify:**
```bash
git status                                    # Should be clean
python config/manage.py makemigrations       # Should run without errors
python config/manage.py migrate              # Should complete
python config/manage.py collectstatic        # Should complete
```

---

## 🔐 Security Pre-Flight Check

- [ ] `SECRET_KEY` is not hardcoded (uses environment variable)
- [ ] `ALLOWED_HOSTS` is set correctly
- [ ] `DEBUG` is set to `False` for production
- [ ] Email credentials are not in code (use environment variables)
- [ ] Database credentials will be in environment variables only
- [ ] HTTPS is enforced (`SECURE_SSL_REDIRECT = True`)
- [ ] CSRF protection is enabled
- [ ] SQL injection vulnerable code reviewed and fixed

**Verify in settings.py:**
```python
# Should have environment variable fallback
SECRET_KEY = os.environ.get('SECRET_KEY', 'fallback-key')

# Should check for production
if not DEBUG:
    SECURE_SSL_REDIRECT = True
    SESSION_COOKIE_SECURE = True
```

---

## 📦 Dependency Check

- [ ] `requirements.txt` is up to date
- [ ] New production dependencies added:
  - [ ] `gunicorn`
  - [ ] `whitenoise`
  - [ ] `psycopg2-binary`
  - [ ] `dj-database-url`
- [ ] No conflicting versions
- [ ] All dependencies are pinned to specific versions

**Verify:**
```bash
pip install -r requirements.txt    # Should complete without errors
```

---

## 🔧 Configuration Files Created

- [ ] `vercel.json` exists and is valid JSON
- [ ] `.vercelignore` exists
- [ ] `build.sh` exists and is executable
- [ ] `config/vercel_settings.py` exists
- [ ] `requirements.txt` updated with production packages

**Verify:**
```bash
cat vercel.json                 # Should show valid JSON
ls -la build.sh               # Should be executable
grep gunicorn requirements.txt # Should find production packages
```

---

## 📝 Git Preparation

- [ ] Add and commit all Vercel files:
```bash
git add vercel.json .vercelignore build.sh requirements.txt
git add config/vercel_settings.py
git add "VERCEL_*.md" vercel_migrate.py DEPLOYMENT_CHECKLIST.md
git commit -m "Add Vercel deployment configuration"
```

- [ ] Update `.gitignore` to exclude `.env`:
```bash
echo ".env" >> .gitignore
git add .gitignore
git commit -m "Update gitignore"
```

- [ ] Push to main branch:
```bash
git push origin main
```

- [ ] Verify push succeeded and GitHub shows all files

---

## ☁️ Vercel Setup

### Create Vercel Account
- [ ] Sign up at https://vercel.com (free tier available)
- [ ] Verify email
- [ ] Link GitHub account

### Create Project
- [ ] Go to Vercel dashboard
- [ ] Click "Add New" → "Project"
- [ ] Import your GitHub repository
- [ ] Select the repository containing your Django project
- [ ] Leave settings as default (Vercel will auto-detect)
- [ ] Click "Import"

### Database Setup
Choose **one** database provider:

**Option A: Vercel Postgres (Easiest)**
- [ ] In Vercel dashboard → "Storage" → "Create Database"
- [ ] Select "Postgres"
- [ ] Create database
- [ ] Copy connection string to clipboard

**Option B: External Provider**
- [ ] Go to Supabase.com / Railway.app / ElephantSQL.com
- [ ] Create account
- [ ] Create new PostgreSQL database
- [ ] Copy connection string to clipboard
- [ ] Keep this string safe (you'll need it in Step 5)

### Environment Variables
- [ ] Go to your Vercel project → "Settings" → "Environment Variables"
- [ ] Add all required variables (see below)
- [ ] Save each one

**Variables to add:**

```
# Security
SECRET_KEY = <generate new key with Python>
DEBUG = False

# Database (CRITICAL)
DATABASE_URL = <paste from database provider>

# Domain
ALLOWED_HOSTS = yourdomain.vercel.app,yourdomain.com,www.yourdomain.com
SITE_URL = https://yourdomain.vercel.app

# Email (configure after deployment)
EMAIL_HOST_USER = your-email@gmail.com
EMAIL_HOST_PASSWORD = <Gmail app password>

# Business Info
BUSINESS_NAME = Your Company Name
BUSINESS_PHONE = +61 2 1234 5678
BUSINESS_EMAIL = contact@your-domain.com
BUSINESS_ADDRESS = Your Address, City, State 2000
WHATSAPP_NUMBER = 61412345678
```

**Generate SECRET_KEY:**
```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

---

## 🚀 Deployment

- [ ] All environment variables are set in Vercel
- [ ] Database is running and accessible
- [ ] Vercel deployment starts automatically (Git push triggers it)
- [ ] Monitor the build in "Deployments" tab
- [ ] Build completes successfully (green checkmark)
- [ ] Vercel provides deployment URL

**Status checks:**
```
✅ Build successful
✅ Deployment complete
✅ Live at https://yourdomain.vercel.app
```

---

## 🗄️ Post-Deployment Database Setup

- [ ] Pull environment variables locally:
```bash
vercel env pull
```

- [ ] Run migrations:
```bash
python config/manage.py migrate
```

- [ ] Create superuser:
```bash
python config/manage.py createsuperuser
```

**Or use the helper script:**
```bash
python vercel_migrate.py
```

---

## ✅ Verification

### Website Accessibility
- [ ] Visit `https://yourdomain.vercel.app` → Page loads
- [ ] Homepage displays correctly
- [ ] Navigation bar visible and functional
- [ ] Services page loads
- [ ] Responsive on mobile devices (use browser dev tools)

### Admin Panel
- [ ] Visit `https://yourdomain.vercel.app/admin/`
- [ ] Login with superuser credentials
- [ ] Dashboard loads
- [ ] Can see Services, Bookings, Customers, etc.

### Functionality Testing
- [ ] Form submission works (try booking form)
- [ ] Email is sent (check inbox)
- [ ] Redirects work correctly
- [ ] Error pages display (try 404 at `/invalid-page/`)

### Database Verification
- [ ] Data appears in admin panel
- [ ] Can add new service from admin
- [ ] Service appears on homepage immediately

### Static Files
- [ ] CSS loads (page is styled, not plain HTML)
- [ ] Images display
- [ ] JavaScript works (if any interactive features)
- [ ] Check browser DevTools → Network tab (no 404s for static files)

---

## 🔧 Configuration Completion

- [ ] Add your services in Django admin
- [ ] Update business information in `settings.py` or admin
- [ ] Configure email (test with booking form)
- [ ] Add testimonials/FAQs if applicable
- [ ] Update contact form recipient email
- [ ] Test all forms (booking, quote, contact)

---

## 🌐 Custom Domain (Optional)

If using custom domain instead of `*.vercel.app`:

- [ ] In Vercel → "Settings" → "Domains"
- [ ] Add custom domain
- [ ] Copy DNS records provided
- [ ] Update DNS settings at your domain registrar
- [ ] Wait for DNS propagation (5-30 minutes)
- [ ] Verify domain works
- [ ] Update `ALLOWED_HOSTS` and `SITE_URL` environment variables
- [ ] SSL certificate auto-issued by Vercel

---

## 📊 Monitoring & Performance

- [ ] Enable Vercel Analytics:
  - [ ] Dashboard → "Analytics"
  - [ ] Review page performance
  - [ ] Check Core Web Vitals

- [ ] Set up monitoring:
  - [ ] Enable error alerts
  - [ ] Configure email notifications
  - [ ] Monitor database connections

---

## 🆘 If Deployment Fails

**Check this order:**

1. [ ] Review Vercel build logs (Deployments tab)
2. [ ] Verify all environment variables are set
3. [ ] Check `vercel.json` is valid JSON
4. [ ] Confirm `requirements.txt` has no syntax errors
5. [ ] Ensure `DATABASE_URL` is correct
6. [ ] Check Git repository has latest code

**Common issues:**
```
Build fails → Check logs for specific error
Database error → Verify DATABASE_URL is correct
404 on assets → Static files not collected properly
App crashes → Check error logs, verify SECRET_KEY
```

See `VERCEL_DEPLOYMENT_GUIDE.md` for detailed troubleshooting.

---

## 📞 Support Resources

| Issue | Resource |
|-------|----------|
| Build errors | Vercel logs + `VERCEL_DEPLOYMENT_GUIDE.md` |
| Database issues | PostgreSQL docs + `VERCEL_DEPLOYMENT_GUIDE.md` |
| Django errors | Django docs + Django error messages |
| Static files | `VERCEL_DEPLOYMENT_GUIDE.md` → Static Files section |
| Email problems | `GMAIL_DELIVERY_FIX.md` or SendGrid docs |

---

## 📋 Post-Launch Maintenance

After going live:

- [ ] Monitor error logs weekly
- [ ] Test forms regularly
- [ ] Check email delivery
- [ ] Update business information as needed
- [ ] Back up database regularly
- [ ] Review Vercel analytics
- [ ] Update Django/dependencies quarterly

---

## ✨ You're Done!

Congratulations! Your Django cleaning services website is now live on Vercel.

**What's next:**
1. Share your site: `https://yourdomain.vercel.app`
2. Add more services and content
3. Monitor performance and user feedback
4. Scale as your business grows

---

## 🎓 Learning Resources

- **Vercel docs:** https://vercel.com/docs
- **Django docs:** https://docs.djangoproject.com/
- **PostgreSQL:** https://www.postgresql.org/docs/
- **WhiteNoise:** http://whitenoise.evans.io/
- **Gunicorn:** https://gunicorn.org/

---

**Deployment Date:** _______________

**Live URL:** _______________

**Admin User:** _______________

**Next Review Date:** _______________

---

**Last Updated:** December 2026
