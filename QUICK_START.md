# 🚀 Quick Start Guide - Hotel Management System

## ⚡ 5-Minute Setup

### Step 1: Open Terminal/Command Prompt
```bash
cd C:\Users\mjais\CascadeProjects\hotel-management-system
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run Application
```bash
python run.py
```

### Step 4: Open Browser
Go to: **http://localhost:5000**

### Step 5: Login
- Username: `admin`
- Password: `admin123`

**That's it! You're ready to go! 🎉**

---

## 📝 Quick Commands Reference

### Local Development
```bash
# Start application
python run.py

# Or directly run Flask app
python api/index.py

# Install/Update dependencies
pip install -r requirements.txt

# Create virtual environment (recommended)
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux
```

### Vercel Deployment
```bash
# Install Vercel CLI
npm install -g vercel

# Login
vercel login

# Deploy
vercel --prod
```

---

## 🎯 Common Tasks

### Task 1: Add a Room
1. Click "🛏️ Rooms" in sidebar
2. Click "+ Add Room"
3. Fill in: Room Number, Type, Price
4. Click "Add Room"

### Task 2: Register Customer
1. Click "👥 Customers" in sidebar
2. Click "+ Add Customer"
3. Fill in: Name, Phone, ID Proof
4. Click "Add Customer"

### Task 3: Create Booking
1. Click "📅 Bookings" in sidebar
2. Click "+ New Booking"
3. Select Room (only available rooms shown)
4. Select Customer
5. Choose Check-in and Check-out dates
6. Click "Create Booking"

### Task 4: Checkout Guest
1. Go to "📅 Bookings"
2. Find active booking
3. Click "Checkout" button
4. Review bill in popup
5. Click "Close"

### Task 5: View Bills
1. Click "💰 Bills" in sidebar
2. View all billing history

---

## 🔧 Troubleshooting Quick Fixes

### Problem: Can't install dependencies
**Solution:**
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Problem: Port 5000 already in use
**Solution:**
Edit `api/index.py`, change:
```python
app.run(debug=True, port=5001)  # Use different port
```

### Problem: Database not found
**Solution:**
Delete `hotel.db` file and restart application (will recreate)

### Problem: Can't login
**Solution:**
- Check credentials: `admin` / `admin123`
- Clear browser cache
- Check browser console for errors

---

## 📊 Project Structure Overview

```
hotel-management-system/
├── api/
│   └── index.py           ← Backend (Flask)
├── static/
│   ├── css/
│   │   └── style.css      ← Styling
│   └── js/
│       ├── common.js      ← Shared functions
│       ├── login.js       ← Login logic
│       ├── dashboard.js   ← Dashboard logic
│       ├── rooms.js       ← Rooms logic
│       ├── customers.js   ← Customers logic
│       ├── booking.js     ← Booking logic
│       └── bills.js       ← Bills logic
├── templates/
│   ├── login.html         ← Login page
│   ├── dashboard.html     ← Dashboard page
│   ├── rooms.html         ← Rooms page
│   ├── customers.html     ← Customers page
│   ├── booking.html       ← Booking page
│   └── bills.html         ← Bills page
├── vercel.json            ← Vercel config
├── requirements.txt       ← Python packages
├── run.py                 ← Quick start script
└── README.md              ← Documentation
```

---

## 🔑 Key Files to Know

### Backend
- **`api/index.py`** - All API endpoints and database logic

### Frontend
- **`templates/*.html`** - All page layouts
- **`static/css/style.css`** - All styling
- **`static/js/*.js`** - All interactive logic

### Configuration
- **`vercel.json`** - Deployment settings
- **`requirements.txt`** - Python dependencies

---

## 💡 Pro Tips

### Tip 1: Use Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate
```
Keeps dependencies isolated and clean.

### Tip 2: Check Logs
Look at terminal output for errors and debugging info.

### Tip 3: Browser DevTools
Press F12 to see JavaScript console and network requests.

### Tip 4: Database Backup
Copy `hotel.db` file regularly to backup your data.

### Tip 5: Test Before Deploy
Always test locally before deploying to Vercel.

---

## 📚 Documentation Files

- **README.md** - Complete project documentation
- **DEPLOYMENT.md** - Detailed deployment guide
- **FEATURES.md** - All features explained
- **SCREENSHOTS.md** - UI descriptions
- **QUICK_START.md** - This file

---

## 🆘 Getting Help

### Check Documentation
1. Read README.md for overview
2. Check DEPLOYMENT.md for deployment issues
3. Review FEATURES.md for feature details

### Debug Steps
1. Check terminal/console for errors
2. Verify all files are present
3. Ensure dependencies are installed
4. Try restarting the application

### Common Error Messages

**"Module not found"**
→ Run: `pip install -r requirements.txt`

**"Port already in use"**
→ Change port or kill existing process

**"Database locked"**
→ Close other connections to database

**"Invalid credentials"**
→ Use: admin / admin123

---

## 🎓 Learning Path

### Beginner
1. ✅ Run application locally
2. ✅ Login and explore UI
3. ✅ Add rooms and customers
4. ✅ Create a test booking

### Intermediate
1. ✅ Understand project structure
2. ✅ Modify CSS styling
3. ✅ Add new room types
4. ✅ Deploy to Vercel

### Advanced
1. ✅ Customize API endpoints
2. ✅ Add new features
3. ✅ Integrate external database
4. ✅ Add authentication roles

---

## 🔄 Update Workflow

### Making Changes
1. Edit files
2. Save changes
3. Restart application (Ctrl+C, then `python run.py`)
4. Refresh browser
5. Test changes

### Deploying Updates
```bash
git add .
git commit -m "Description of changes"
git push
# Vercel auto-deploys
```

---

## 📞 Support Resources

### Documentation
- Flask: https://flask.palletsprojects.com
- Vercel: https://vercel.com/docs
- SQLite: https://www.sqlite.org/docs.html

### Community
- Stack Overflow: Search for specific errors
- GitHub Issues: Report bugs
- Flask Discord: Ask questions

---

## ✅ Pre-Deployment Checklist

- [ ] Application runs locally without errors
- [ ] All features tested and working
- [ ] Database initializes correctly
- [ ] Login works with default credentials
- [ ] All pages load correctly
- [ ] Forms validate properly
- [ ] Tables display data
- [ ] Checkout generates bills
- [ ] No console errors in browser
- [ ] Responsive design works on mobile

---

## 🎯 Next Steps After Setup

1. **Explore the Application**
   - Try all features
   - Create test data
   - Understand the workflow

2. **Customize**
   - Change colors in CSS
   - Add your hotel name
   - Modify room types

3. **Deploy**
   - Push to GitHub
   - Deploy on Vercel
   - Share with others

4. **Enhance**
   - Add new features
   - Improve UI/UX
   - Integrate services

---

## 🌟 Success Indicators

You'll know everything is working when:
- ✅ Application starts without errors
- ✅ Login page loads with styling
- ✅ Dashboard shows statistics
- ✅ Can add rooms and customers
- ✅ Can create bookings
- ✅ Checkout generates bills
- ✅ All pages navigate correctly

---

## 🎉 You're All Set!

**Your Hotel Management System is ready to use!**

Start by:
1. Adding some rooms
2. Registering customers
3. Creating bookings
4. Processing checkouts

**Happy Managing! 🏨**

---

## 📋 Quick Reference Card

```
┌─────────────────────────────────────────┐
│   HOTEL MANAGEMENT SYSTEM - QUICK REF   │
├─────────────────────────────────────────┤
│ START:    python run.py                 │
│ URL:      http://localhost:5000         │
│ LOGIN:    admin / admin123              │
├─────────────────────────────────────────┤
│ PAGES:                                  │
│   📊 Dashboard  - Statistics            │
│   🛏️  Rooms      - Manage rooms         │
│   👥 Customers  - Manage customers      │
│   📅 Bookings   - Create/view bookings  │
│   💰 Bills      - View billing history  │
├─────────────────────────────────────────┤
│ WORKFLOW:                               │
│   1. Add Rooms                          │
│   2. Register Customers                 │
│   3. Create Bookings                    │
│   4. Checkout & Generate Bills          │
├─────────────────────────────────────────┤
│ DEPLOY:   vercel --prod                 │
│ HELP:     Check README.md               │
└─────────────────────────────────────────┘
```

---

**Keep this guide handy for quick reference! 📌**
