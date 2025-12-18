# 🏨 Hotel Management System

A complete web-based Hotel Management System built with Python Flask backend and vanilla HTML/CSS/JavaScript frontend. Designed for Vercel deployment with serverless functions.

## 📋 Features

### 1. Admin Authentication
- Secure login system with username/password
- Session management
- Default credentials: `admin` / `admin123`

### 2. Dashboard
- Real-time statistics display
- Total rooms count
- Available rooms count
- Occupied rooms count
- Total bookings count

### 3. Room Management
- Add new rooms with room number, type, and price
- View all rooms in a table format
- Update room status (Available/Occupied)
- Room types: Single, Double, Suite, Deluxe

### 4. Customer Management
- Add customer details (name, phone, ID proof)
- View all registered customers
- Customer history tracking

### 5. Booking Management
- Create new bookings with room and customer selection
- Automatic room availability checking
- Check-in and check-out date management
- Prevent double booking
- Checkout functionality

### 6. Billing System
- Automatic bill calculation based on number of days
- Display detailed bill information
- Store billing history
- View all past bills

## 🛠️ Tech Stack

### Backend
- **Python 3.9+**
- **Flask** - Web framework
- **SQLite** - Database
- **Flask-CORS** - Cross-origin resource sharing

### Frontend
- **HTML5** - Structure
- **CSS3** - Styling (responsive design)
- **JavaScript (ES6+)** - Interactivity and API calls

## 📁 Project Structure

```
hotel-management-system/
├── api/
│   └── index.py              # Flask backend (Vercel serverless function)
├── static/
│   ├── css/
│   │   └── style.css         # All CSS styles
│   └── js/
│       ├── common.js         # Common JavaScript functions
│       ├── login.js          # Login page logic
│       ├── dashboard.js      # Dashboard logic
│       ├── rooms.js          # Room management logic
│       ├── customers.js      # Customer management logic
│       ├── booking.js        # Booking management logic
│       └── bills.js          # Bills page logic
├── templates/
│   ├── login.html            # Login page
│   ├── dashboard.html        # Dashboard page
│   ├── rooms.html            # Room management page
│   ├── customers.html        # Customer management page
│   ├── booking.html          # Booking management page
│   └── bills.html            # Bills page
├── vercel.json               # Vercel configuration
├── requirements.txt          # Python dependencies
├── .gitignore               # Git ignore file
└── README.md                # This file
```

## 🗄️ Database Schema

### Tables

#### 1. users
```sql
- id (INTEGER, PRIMARY KEY)
- username (TEXT, UNIQUE)
- password (TEXT, hashed)
- created_at (TIMESTAMP)
```

#### 2. rooms
```sql
- id (INTEGER, PRIMARY KEY)
- room_number (TEXT, UNIQUE)
- room_type (TEXT)
- price (REAL)
- status (TEXT: 'Available' or 'Occupied')
- created_at (TIMESTAMP)
```

#### 3. customers
```sql
- id (INTEGER, PRIMARY KEY)
- name (TEXT)
- phone (TEXT)
- id_proof (TEXT)
- created_at (TIMESTAMP)
```

#### 4. bookings
```sql
- id (INTEGER, PRIMARY KEY)
- room_id (INTEGER, FOREIGN KEY)
- customer_id (INTEGER, FOREIGN KEY)
- check_in (DATE)
- check_out (DATE)
- status (TEXT: 'Active' or 'Completed')
- created_at (TIMESTAMP)
```

#### 5. bills
```sql
- id (INTEGER, PRIMARY KEY)
- booking_id (INTEGER, FOREIGN KEY)
- customer_name (TEXT)
- room_number (TEXT)
- check_in (DATE)
- check_out (DATE)
- days (INTEGER)
- price_per_day (REAL)
- total_amount (REAL)
- created_at (TIMESTAMP)
```

## 🚀 Local Development Setup

### Prerequisites
- Python 3.9 or higher
- pip (Python package manager)

### Installation Steps

1. **Clone or download the project**
   ```bash
   cd C:\Users\mjais\CascadeProjects\hotel-management-system
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   ```

3. **Activate virtual environment**
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - Mac/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the application**
   ```bash
   python api/index.py
   ```

6. **Access the application**
   - Open browser and go to: `http://localhost:5000`
   - Login with default credentials:
     - Username: `admin`
     - Password: `admin123`

## 🌐 Vercel Deployment

### Step 1: Prepare for Deployment

1. **Install Vercel CLI** (optional, but recommended)
   ```bash
   npm install -g vercel
   ```

2. **Create a Vercel account**
   - Go to [vercel.com](https://vercel.com)
   - Sign up with GitHub, GitLab, or Bitbucket

### Step 2: Deploy via Vercel Dashboard

1. **Push code to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin YOUR_GITHUB_REPO_URL
   git push -u origin main
   ```

2. **Import project in Vercel**
   - Go to [vercel.com/dashboard](https://vercel.com/dashboard)
   - Click "Add New Project"
   - Import your GitHub repository
   - Vercel will auto-detect the configuration from `vercel.json`

3. **Configure environment variables** (optional)
   - In Vercel dashboard, go to Project Settings > Environment Variables
   - Add `SECRET_KEY` with a random string value (for session security)

4. **Deploy**
   - Click "Deploy"
   - Wait for deployment to complete
   - Your app will be live at `https://your-project.vercel.app`

### Step 3: Deploy via Vercel CLI

```bash
# Login to Vercel
vercel login

# Deploy
vercel

# Deploy to production
vercel --prod
```

## 📱 Usage Guide

### 1. Login
- Navigate to the application URL
- Enter username: `admin`
- Enter password: `admin123`
- Click "Login"

### 2. Dashboard
- View real-time statistics
- Quick access to all features via navigation

### 3. Managing Rooms
- Click "Rooms" in sidebar
- Click "+ Add Room" to add new room
- Fill in room details (number, type, price)
- Update room status as needed

### 4. Managing Customers
- Click "Customers" in sidebar
- Click "+ Add Customer" to register new customer
- Fill in customer details (name, phone, ID proof)

### 5. Creating Bookings
- Click "Bookings" in sidebar
- Click "+ New Booking"
- Select available room
- Select customer
- Choose check-in and check-out dates
- Click "Create Booking"

### 6. Checkout & Billing
- Go to "Bookings" page
- Find active booking
- Click "Checkout" button
- Bill will be automatically generated and displayed
- Bill is saved in the database

### 7. Viewing Bills
- Click "Bills" in sidebar
- View all billing history
- See detailed information for each bill

## 🔒 Security Features

- Password hashing using SHA-256
- Session-based authentication
- CSRF protection via Flask sessions
- Input validation on both frontend and backend
- SQL injection prevention using parameterized queries

## 🎨 UI Features

- **Responsive Design** - Works on desktop, tablet, and mobile
- **Modern Interface** - Clean and professional design
- **Color-coded Status** - Easy visual identification
- **Interactive Forms** - User-friendly input forms
- **Real-time Updates** - Dynamic content loading
- **Modal Dialogs** - For bill display and confirmations

## 🐛 Troubleshooting

### Database Issues
- **Problem**: Database not found
- **Solution**: The database is automatically created on first run. Make sure the application has write permissions.

### Vercel Deployment Issues
- **Problem**: 500 Internal Server Error
- **Solution**: Check Vercel logs in the dashboard. Ensure all dependencies are in `requirements.txt`.

### Login Issues
- **Problem**: Cannot login with default credentials
- **Solution**: Database might not be initialized. Restart the application to trigger database initialization.

### Room Booking Issues
- **Problem**: Cannot book available room
- **Solution**: Check date validation. Check-out date must be after check-in date.

## 📝 API Endpoints

### Authentication
- `POST /api/login` - User login
- `POST /api/logout` - User logout
- `GET /api/check-session` - Check login status

### Dashboard
- `GET /api/dashboard-stats` - Get dashboard statistics

### Rooms
- `GET /api/rooms` - Get all rooms
- `POST /api/rooms` - Add new room
- `PUT /api/rooms/<id>/status` - Update room status

### Customers
- `GET /api/customers` - Get all customers
- `POST /api/customers` - Add new customer

### Bookings
- `GET /api/bookings` - Get all bookings
- `POST /api/bookings` - Create new booking
- `POST /api/bookings/<id>/checkout` - Checkout and generate bill

### Bills
- `GET /api/bills` - Get all bills
- `GET /api/bills/<id>` - Get specific bill

## 🔄 Future Enhancements

- [ ] User registration and role management
- [ ] Email notifications for bookings
- [ ] Payment gateway integration
- [ ] Advanced reporting and analytics
- [ ] Room images and gallery
- [ ] Online booking for customers
- [ ] Multi-language support
- [ ] Export bills as PDF
- [ ] Backup and restore functionality

## 📄 License

This project is open-source and available for educational purposes.

## 👨‍💻 Developer Notes

- The application uses SQLite for simplicity. For production, consider PostgreSQL.
- Session data is stored in-memory. For production, use Redis or database sessions.
- The database file is stored in `/tmp` on Vercel (ephemeral storage).
- For persistent data on Vercel, integrate with a cloud database service.

## 🤝 Contributing

Feel free to fork this project and submit pull requests for improvements.

## 📞 Support

For issues or questions, please create an issue in the repository.

---

**Built with ❤️ using Flask and Vanilla JavaScript**
