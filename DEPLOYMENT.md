# 🚀 Deployment Guide - Hotel Management System

## Table of Contents
1. [Local Development](#local-development)
2. [Vercel Deployment](#vercel-deployment)
3. [Environment Variables](#environment-variables)
4. [Database Considerations](#database-considerations)
5. [Troubleshooting](#troubleshooting)

---

## 🖥️ Local Development

### Prerequisites
- Python 3.9 or higher
- pip (Python package manager)
- Git (for version control)

### Step-by-Step Setup

#### 1. Navigate to Project Directory
```bash
cd C:\Users\mjais\CascadeProjects\hotel-management-system
```

#### 2. Create Virtual Environment
```bash
# Windows
python -m venv venv

# Mac/Linux
python3 -m venv venv
```

#### 3. Activate Virtual Environment
```bash
# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

#### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

#### 5. Run the Application
```bash
python api/index.py
```

#### 6. Access the Application
- Open your browser
- Go to: `http://localhost:5000`
- Login with:
  - Username: `admin`
  - Password: `admin123`

---

## 🌐 Vercel Deployment

### Method 1: Deploy via Vercel Dashboard (Recommended for Beginners)

#### Step 1: Prepare Your Code

1. **Create a GitHub Repository**
   - Go to [github.com](https://github.com)
   - Create a new repository (e.g., `hotel-management-system`)
   - Don't initialize with README (we already have one)

2. **Push Code to GitHub**
   ```bash
   # Initialize git repository
   git init
   
   # Add all files
   git add .
   
   # Commit
   git commit -m "Initial commit: Hotel Management System"
   
   # Add remote repository
   git remote add origin https://github.com/YOUR_USERNAME/hotel-management-system.git
   
   # Push to GitHub
   git branch -M main
   git push -u origin main
   ```

#### Step 2: Deploy on Vercel

1. **Sign Up/Login to Vercel**
   - Go to [vercel.com](https://vercel.com)
   - Sign up using GitHub account (recommended)

2. **Import Project**
   - Click "Add New Project" or "Import Project"
   - Select your GitHub repository
   - Vercel will automatically detect the configuration

3. **Configure Project**
   - **Project Name**: Choose a name (e.g., `hotel-management-system`)
   - **Framework Preset**: Other (Vercel will auto-detect)
   - **Root Directory**: Leave as `./`
   - **Build Command**: Leave empty (not needed)
   - **Output Directory**: Leave empty (not needed)

4. **Environment Variables** (Optional but Recommended)
   - Click "Environment Variables"
   - Add variable:
     - Name: `SECRET_KEY`
     - Value: Generate a random string (e.g., use an online generator)
   - This enhances session security

5. **Deploy**
   - Click "Deploy"
   - Wait 1-2 minutes for deployment
   - You'll get a URL like: `https://hotel-management-system.vercel.app`

#### Step 3: Test Your Deployment

1. Visit your Vercel URL
2. Login with default credentials
3. Test all features

---

### Method 2: Deploy via Vercel CLI (For Advanced Users)

#### Step 1: Install Vercel CLI
```bash
npm install -g vercel
```

#### Step 2: Login to Vercel
```bash
vercel login
```

#### Step 3: Deploy
```bash
# Navigate to project directory
cd C:\Users\mjais\CascadeProjects\hotel-management-system

# Deploy to preview
vercel

# Deploy to production
vercel --prod
```

#### Step 4: Follow Prompts
- Set up and deploy? `Y`
- Which scope? Select your account
- Link to existing project? `N` (first time)
- What's your project's name? `hotel-management-system`
- In which directory is your code located? `./`

---

## 🔐 Environment Variables

### Required Variables (Optional but Recommended)

| Variable | Description | Example |
|----------|-------------|---------|
| `SECRET_KEY` | Flask session secret key | `a1b2c3d4e5f6g7h8i9j0` |

### How to Set Environment Variables in Vercel

1. Go to your project in Vercel Dashboard
2. Click "Settings"
3. Click "Environment Variables"
4. Add variables:
   - Name: `SECRET_KEY`
   - Value: Your secret key
   - Environment: Production, Preview, Development
5. Click "Save"
6. Redeploy your application

### Generating a Secret Key

**Python Method:**
```python
import secrets
print(secrets.token_hex(32))
```

**Online Method:**
- Use: https://randomkeygen.com/
- Copy a "Fort Knox Password"

---

## 🗄️ Database Considerations

### Local Development
- Uses SQLite database file: `hotel.db`
- Stored in project root directory
- Persistent across restarts

### Vercel Deployment
- Uses SQLite in `/tmp` directory
- **IMPORTANT**: `/tmp` is ephemeral (temporary)
- Data is lost when serverless function restarts
- Suitable for testing and demo purposes

### Production Database Options

For production use with persistent data, consider:

#### Option 1: Vercel Postgres
```bash
# Install Vercel Postgres
vercel postgres create
```

#### Option 2: PlanetScale (MySQL)
- Free tier available
- Serverless MySQL database
- Easy integration with Vercel

#### Option 3: Supabase (PostgreSQL)
- Free tier available
- PostgreSQL database
- Built-in authentication

#### Option 4: MongoDB Atlas
- Free tier available
- NoSQL database
- Global distribution

### Modifying for Production Database

To use a production database, modify `api/index.py`:

```python
# Replace SQLite connection with your database
# Example for PostgreSQL:
import psycopg2
from urllib.parse import urlparse

DATABASE_URL = os.environ.get('DATABASE_URL')
url = urlparse(DATABASE_URL)

conn = psycopg2.connect(
    database=url.path[1:],
    user=url.username,
    password=url.password,
    host=url.hostname,
    port=url.port
)
```

---

## 🔧 Troubleshooting

### Issue 1: Application Not Loading

**Symptoms:**
- Blank page or 500 error

**Solutions:**
1. Check Vercel deployment logs
2. Verify all files are committed to Git
3. Ensure `vercel.json` is correctly configured
4. Check Python version compatibility

### Issue 2: Database Errors

**Symptoms:**
- "Database not found" error
- Data not persisting

**Solutions:**
1. **Local**: Ensure write permissions in project directory
2. **Vercel**: Remember that `/tmp` is ephemeral
3. Consider using a production database (see above)

### Issue 3: Login Not Working

**Symptoms:**
- Cannot login with default credentials

**Solutions:**
1. Database might not be initialized
2. Check browser console for errors
3. Verify API endpoints are accessible
4. Clear browser cache and cookies

### Issue 4: Static Files Not Loading

**Symptoms:**
- No CSS styling
- JavaScript not working

**Solutions:**
1. Verify file paths in HTML templates
2. Check `static` folder structure
3. Ensure Vercel is serving static files correctly
4. Check browser console for 404 errors

### Issue 5: CORS Errors

**Symptoms:**
- API calls failing from frontend

**Solutions:**
1. Verify Flask-CORS is installed
2. Check CORS configuration in `api/index.py`
3. Ensure API endpoints are correct

---

## 📊 Monitoring Your Deployment

### Vercel Dashboard
- **Analytics**: View visitor statistics
- **Logs**: Check runtime logs for errors
- **Deployments**: View deployment history
- **Domains**: Add custom domain

### Accessing Logs
1. Go to Vercel Dashboard
2. Select your project
3. Click "Deployments"
4. Click on a deployment
5. Click "View Function Logs"

---

## 🔄 Updating Your Deployment

### Automatic Deployment (Recommended)
When connected to GitHub:
1. Make changes to your code
2. Commit and push to GitHub
   ```bash
   git add .
   git commit -m "Update: description of changes"
   git push
   ```
3. Vercel automatically deploys the changes

### Manual Deployment
Using Vercel CLI:
```bash
vercel --prod
```

---

## 🌍 Custom Domain Setup

### Step 1: Purchase Domain
- Use providers like: Namecheap, GoDaddy, Google Domains

### Step 2: Add Domain in Vercel
1. Go to Project Settings
2. Click "Domains"
3. Add your domain
4. Follow DNS configuration instructions

### Step 3: Configure DNS
- Add DNS records as instructed by Vercel
- Wait for DNS propagation (can take up to 48 hours)

---

## 🔒 Security Best Practices

### 1. Change Default Credentials
After deployment, add a new admin user and remove default one.

### 2. Use Environment Variables
Never hardcode sensitive information.

### 3. Enable HTTPS
Vercel provides free SSL certificates automatically.

### 4. Regular Updates
Keep dependencies updated:
```bash
pip list --outdated
pip install --upgrade package-name
```

### 5. Database Security
- Use strong passwords
- Enable SSL connections
- Restrict IP access

---

## 📈 Performance Optimization

### 1. Enable Caching
Add caching headers in Flask:
```python
@app.after_request
def add_header(response):
    response.cache_control.max_age = 300
    return response
```

### 2. Optimize Database Queries
- Use indexes
- Limit result sets
- Use pagination

### 3. Minify Static Files
- Minify CSS and JavaScript
- Compress images
- Use CDN for static assets

---

## 🎯 Testing Checklist

Before deploying to production:

- [ ] Test all features locally
- [ ] Verify login/logout functionality
- [ ] Test room management (add, update status)
- [ ] Test customer management (add, view)
- [ ] Test booking creation
- [ ] Test checkout and billing
- [ ] Verify all API endpoints
- [ ] Check responsive design on mobile
- [ ] Test in different browsers
- [ ] Verify error handling
- [ ] Check security measures

---

## 📞 Getting Help

### Vercel Support
- Documentation: [vercel.com/docs](https://vercel.com/docs)
- Community: [github.com/vercel/vercel/discussions](https://github.com/vercel/vercel/discussions)

### Flask Documentation
- Official Docs: [flask.palletsprojects.com](https://flask.palletsprojects.com)

---

## 🎉 Success!

Your Hotel Management System is now deployed and ready to use!

**Next Steps:**
1. Share your application URL
2. Gather user feedback
3. Plan future enhancements
4. Monitor usage and performance

---

**Happy Deploying! 🚀**
