# Vercel Deployment Files Reference

This document explains each file created for Vercel deployment.

## 📂 File Structure

```
cleaning_services/
├── vercel.json                          🔧 Vercel build configuration
├── .vercelignore                        🚫 Files to exclude from deployment
├── build.sh                             🛠️  Build script
├── vercel_migrate.py                    🗄️  Migration helper script
├── requirements.txt                     📦 Updated with production deps
│
├── VERCEL_QUICK_START.md                ⭐ START HERE - Quick setup
├── VERCEL_DEPLOYMENT_GUIDE.md           📖 Complete guide
├── VERCEL_SETUP_COMPLETE.md             ✅ What was configured
├── VERCEL_FILES_REFERENCE.md            📋 This file
│
└── config/
    └── vercel_settings.py               ⚙️  Production settings template
```

---

## 🔧 Configuration Files

### `vercel.json`
**Purpose:** Tell Vercel how to build your Django app

**What it does:**
- Specifies Python as the runtime
- Sets up routes for static files
- Configures environment variables
- Points to `config/wsgi.py` as the application

**When changed:** Rarely - Vercel handles most things automatically

```json
{
  "builds": [
    {"src": "config/wsgi.py", "use": "@vercel/python"},
    {"src": "static/**", "use": "@vercel/static"}
  ],
  "routes": [
    {"src": "/static/(.*)", "dest": "/static/$1"},
    {"src": "/(.*)", "dest": "config/wsgi.py"}
  ]
}
```

---

### `.vercelignore`
**Purpose:** Reduce deployment size by excluding unnecessary files

**What it excludes:**
- `.git` - Git history (large)
- `__pycache__` - Python cache files
- `.env` - Local environment file
- `*.md` - Documentation files
- Database files
- Virtual environments

**When changed:** When you have additional large files to exclude

**Current exclusions:**
```
.git/
__pycache__/
*.pyc
.env
.env.example
*.sqlite3
media/
venv/
ENV/
```

---

### `build.sh`
**Purpose:** Automatically prepare your app for deployment

**What it does:**
1. Installs Python dependencies
2. Runs Django migrations
3. Collects static files

**When run:** Automatically by Vercel on every deployment

**Manual run (if needed):**
```bash
bash build.sh
```

---

### `config/vercel_settings.py`
**Purpose:** Production settings template for Vercel

**What it includes:**
- Security settings (HTTPS, secure cookies)
- Static file configuration
- Logging setup
- Trust headers for Vercel proxies

**How to use:**
- Already integrated via `settings.py`
- Or import manually: `from config.vercel_settings import *`

---

## 📚 Documentation Files

### `VERCEL_QUICK_START.md` ⭐
**Read this first!**

**Contains:**
- Pre-deployment checklist
- 5-minute step-by-step setup
- Environment variables needed
- Common issues quick fixes

**Best for:** Getting deployed quickly

---

### `VERCEL_DEPLOYMENT_GUIDE.md`
**Read this for details**

**Contains:**
- Detailed step-by-step instructions
- Database setup options
- Post-deployment configuration
- Troubleshooting guide
- Scaling information
- Performance optimization tips

**Best for:** Understanding every step, troubleshooting

---

### `VERCEL_SETUP_COMPLETE.md`
**Reference guide**

**Contains:**
- Summary of what was configured
- Checklist before deploying
- Environment variables reference
- Important notes about database/email/media
- Deployment checklist

**Best for:** Reviewing what's configured, before/after deployment

---

### `VERCEL_FILES_REFERENCE.md`
**You are here**

**Contains:**
- Explanation of each file
- File structure
- When to modify each file
- Quick lookup guide

**Best for:** Understanding the setup

---

## 🛠️ Helper Scripts

### `vercel_migrate.py`
**Purpose:** Set up your database after deployment

**What it does:**
1. Checks database connection
2. Runs migrations
3. Collects static files
4. Creates superuser (interactive)

**How to use:**
```bash
vercel env pull
python vercel_migrate.py
```

**When to run:**
- After first deployment to Vercel
- After making new migrations
- When resetting the database

---

## 📦 Updated Dependencies

### New packages in `requirements.txt`:

```
gunicorn==21.2.0           # Production WSGI server
whitenoise==6.6.0          # Serve static files
psycopg2-binary==2.9.9     # PostgreSQL support
dj-database-url==2.1.0     # Parse DATABASE_URL
```

### Why each is needed:

| Package | Purpose | Why Needed |
|---------|---------|-----------|
| gunicorn | WSGI server | Vercel needs a production server |
| whitenoise | Static files | Serve CSS/JS/images in production |
| psycopg2-binary | PostgreSQL driver | Connect to PostgreSQL database |
| dj-database-url | URL parser | Parse DATABASE_URL env variable |

---

## 🔄 How Everything Works Together

```
1. You push code to GitHub
                ↓
2. Vercel detects push
                ↓
3. Vercel runs: build.sh
   - Installs from requirements.txt
   - Runs migrations
   - Collects static files
                ↓
4. Vercel starts Gunicorn
   - Runs your Django app
                ↓
5. WhiteNoise serves static files
   - Automatically
   - Via Vercel CDN
                ↓
6. App is live!
   - https://yourdomain.vercel.app
```

---

## ✏️ When to Modify Files

### `vercel.json`
⚠️ **Rarely modify**
- Only if Vercel build process changes
- Contact support if you're unsure

### `.vercelignore`
✏️ **Modify when:**
- You have large files to exclude
- You want faster deployments
- You have sensitive files to exclude

**Example addition:**
```
# Exclude large media files
media/images/original/*.jpg
# Exclude test databases
test_*.sqlite3
```

### `build.sh`
✏️ **Modify when:**
- You need additional setup steps
- You have custom build process
- You need to seed data

**Example addition:**
```bash
# Create cache directory
mkdir -p /tmp/cache

# Load initial data
python config/manage.py loaddata initial_data.json
```

### `requirements.txt`
✏️ **Modify when:**
- Adding new Python packages
- Upgrading Django or dependencies
- Using new third-party apps

**How to add packages:**
```bash
pip install new-package
pip freeze > requirements.txt
# Then review and edit to match current versions
```

### `settings.py`
✏️ **Modify when:**
- Adding new Django apps
- Changing database backend
- Adding new middleware

**Don't modify:**
- Database configuration (uses DATABASE_URL)
- SECRET_KEY (use environment variable)
- DEBUG (use environment variable)

---

## 🎯 Deployment Process Flowchart

```
┌─────────────────────────────────────────┐
│ You: Push to GitHub                     │
│ git push origin main                    │
└─────────────┬───────────────────────────┘
              │
┌─────────────▼───────────────────────────┐
│ Vercel: Detects push                    │
│ Triggers build                          │
└─────────────┬───────────────────────────┘
              │
┌─────────────▼───────────────────────────┐
│ Build Step 1: Install                   │
│ pip install -r requirements.txt         │
└─────────────┬───────────────────────────┘
              │
┌─────────────▼───────────────────────────┐
│ Build Step 2: Run build.sh              │
│ - python manage.py migrate              │
│ - python manage.py collectstatic        │
└─────────────┬───────────────────────────┘
              │
┌─────────────▼───────────────────────────┐
│ Build Step 3: Start app                 │
│ gunicorn config.wsgi:application        │
└─────────────┬───────────────────────────┘
              │
┌─────────────▼───────────────────────────┐
│ ✅ App is live!                         │
│ https://yourdomain.vercel.app           │
└─────────────────────────────────────────┘
```

---

## 🆘 Quick Troubleshooting Reference

### File/Setting Issue
| Problem | File to Check | Fix |
|---------|---------------|----|
| Build fails | `vercel.json` logs | Check Vercel build logs |
| Database error | `settings.py` → DATABASE_URL | Verify PostgreSQL URL |
| Static files missing | `.vercelignore`, `build.sh` | Run collectstatic |
| Wrong Python version | `vercel.json` | Vercel uses latest Python 3 |
| App not starting | `config/wsgi.py` | Check error logs |

### More Help
- Full guide: `VERCEL_DEPLOYMENT_GUIDE.md`
- Quick setup: `VERCEL_QUICK_START.md`
- Deployment status: `VERCEL_SETUP_COMPLETE.md`

---

## 🚀 Summary

| File | Purpose | Modify? | Priority |
|------|---------|---------|----------|
| `vercel.json` | Build config | ❌ No | 🔴 Critical |
| `.vercelignore` | Exclude files | ✏️ Maybe | 🟡 Low |
| `build.sh` | Build script | ✏️ Maybe | 🟡 Low |
| `requirements.txt` | Dependencies | ✏️ When needed | 🔴 Critical |
| `settings.py` | Django config | ✅ For app changes | 🔴 Critical |
| `.env` | Local config | ✏️ Not deployed | 🟡 Low |
| Docs | Documentation | ✏️ For reference | 🟢 Info |

---

## 📞 Support

For issues:
1. Check `VERCEL_DEPLOYMENT_GUIDE.md` troubleshooting section
2. Review Vercel build logs in dashboard
3. Check Django logs: Vercel → Deployments → Logs
4. Verify environment variables: Vercel → Settings → Environment Variables

---

**Last Updated:** December 2026

*Keep this file handy for reference when deploying or troubleshooting!*
