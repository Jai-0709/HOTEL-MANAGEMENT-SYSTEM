# 📋 Features Documentation - Hotel Management System

## Overview
This document provides detailed information about all features available in the Hotel Management System.

---

## 🔐 1. Authentication System

### Login Page
**Location:** `/` (root URL)

**Features:**
- Username and password authentication
- Secure password hashing (SHA-256)
- Session management
- Error message display for invalid credentials
- Remember login state across pages

**Default Credentials:**
- Username: `admin`
- Password: `admin123`

**Security Features:**
- Passwords are hashed before storage
- Session-based authentication
- Automatic logout on session expiry
- Protected routes (redirect to login if not authenticated)

---

## 📊 2. Dashboard

### Overview Statistics
**Location:** `/dashboard`

**Features:**
- **Total Rooms**: Display count of all rooms in the system
- **Available Rooms**: Count of rooms ready for booking
- **Occupied Rooms**: Count of currently occupied rooms
- **Total Bookings**: Count of all bookings (active and completed)

**Real-time Updates:**
- Statistics update automatically when changes are made
- Color-coded stat cards for easy visualization
- Icon-based representation

**Quick Actions:**
- Direct links to create new booking
- Quick access to room management
- View customers button

---

## 🛏️ 3. Room Management

### View Rooms
**Location:** `/rooms`

**Features:**
- Display all rooms in a table format
- Columns: Room Number, Type, Price, Status, Actions
- Color-coded status badges:
  - 🟢 Green: Available
  - 🔴 Red: Occupied

### Add New Room
**Features:**
- Room Number (unique identifier)
- Room Type selection:
  - Single
  - Double
  - Suite
  - Deluxe
- Price per day (in ₹)
- Automatic status set to "Available"

**Validation:**
- Room number must be unique
- All fields are required
- Price must be a positive number

### Update Room Status
**Features:**
- Toggle between Available and Occupied
- One-click status change
- Automatic update in database
- Instant UI refresh

**Status Rules:**
- Available → Can be booked
- Occupied → Cannot be booked (until marked available)

---

## 👥 4. Customer Management

### View Customers
**Location:** `/customers`

**Features:**
- Display all registered customers
- Columns: ID, Name, Phone, ID Proof, Registration Date
- Sortable by registration date (newest first)

### Add New Customer
**Features:**
- Full Name
- Phone Number
- ID Proof (Aadhar, Passport, Driver's License, etc.)
- Automatic timestamp for registration

**Validation:**
- All fields are required
- Phone number format validation
- ID proof documentation

**Use Cases:**
- Register walk-in customers
- Pre-register customers for future bookings
- Maintain customer database for records

---

## 📅 5. Booking Management

### View Bookings
**Location:** `/booking`

**Features:**
- Display all bookings (active and completed)
- Comprehensive information:
  - Booking ID
  - Customer Name and Phone
  - Room Number and Type
  - Check-in Date
  - Check-out Date
  - Status (Active/Completed)
- Action buttons for active bookings

### Create New Booking
**Features:**
- Select from available rooms only
- Select from registered customers
- Choose check-in date
- Choose check-out date
- Automatic validation

**Validation Rules:**
1. Room must be available
2. Customer must be registered
3. Check-out date must be after check-in date
4. No overlapping bookings for same room
5. Dates cannot be in the past

**Automatic Actions:**
- Room status changes to "Occupied" upon booking
- Booking status set to "Active"
- Timestamp recorded

### Checkout Process
**Features:**
- One-click checkout for active bookings
- Automatic bill generation
- Room status changes to "Available"
- Booking status changes to "Completed"

**Bill Calculation:**
- Number of days = Check-out date - Check-in date
- Minimum charge: 1 day
- Total Amount = Days × Price per Day

---

## 💰 6. Billing System

### View Bills
**Location:** `/bills`

**Features:**
- Display all generated bills
- Comprehensive billing information:
  - Bill ID
  - Customer Name
  - Room Number
  - Check-in and Check-out Dates
  - Number of Days
  - Price per Day
  - Total Amount
  - Bill Generation Date

**Bill Details:**
- Automatically generated during checkout
- Permanent record in database
- Cannot be modified (for audit purposes)

### Bill Generation
**Automatic Process:**
1. Triggered when booking is checked out
2. Calculates number of days stayed
3. Multiplies by room price per day
4. Generates unique bill ID
5. Stores in database
6. Displays to user

**Bill Display:**
- Modal popup with detailed information
- Professional formatting
- Clear breakdown of charges
- Print-friendly layout

---

## 🎨 7. User Interface Features

### Responsive Design
- **Desktop**: Full sidebar navigation, multi-column layouts
- **Tablet**: Adjusted layouts, readable tables
- **Mobile**: Stacked layouts, touch-friendly buttons

### Navigation
- **Sidebar Menu**: Always accessible on desktop
- **Active Page Indicator**: Highlighted current page
- **Breadcrumb**: Clear page identification
- **Logout**: Available from any page

### Visual Elements
- **Color Scheme**: Professional blue and gray palette
- **Icons**: Emoji-based for universal understanding
- **Badges**: Color-coded status indicators
- **Cards**: Clean, shadowed containers
- **Tables**: Striped rows, hover effects

### Forms
- **Inline Validation**: Real-time error checking
- **Clear Labels**: Descriptive field names
- **Placeholders**: Example input format
- **Required Fields**: Marked clearly
- **Submit Buttons**: Clear call-to-action

### Feedback
- **Success Messages**: Alert-based confirmations
- **Error Messages**: Clear error descriptions
- **Loading States**: "Loading..." text while fetching data
- **Empty States**: Helpful messages when no data

---

## 🔄 8. Data Flow

### Room Booking Flow
```
1. Customer Registration (if new)
   ↓
2. Check Room Availability
   ↓
3. Create Booking
   ↓
4. Room Status → Occupied
   ↓
5. Guest Stay Period
   ↓
6. Checkout
   ↓
7. Generate Bill
   ↓
8. Room Status → Available
```

### Database Relationships
```
Bookings
├── References: Rooms (room_id)
├── References: Customers (customer_id)
└── Referenced by: Bills (booking_id)
```

---

## 🛡️ 9. Security Features

### Authentication
- Session-based login
- Password hashing (SHA-256)
- Automatic session expiry
- Protected routes

### Data Validation
- Frontend validation (JavaScript)
- Backend validation (Python)
- SQL injection prevention (parameterized queries)
- XSS protection (input sanitization)

### Access Control
- All pages require authentication
- Automatic redirect to login if not authenticated
- Session verification on each request

---

## 📱 10. API Endpoints

### Authentication Endpoints
```
POST   /api/login          - User login
POST   /api/logout         - User logout
GET    /api/check-session  - Check login status
```

### Dashboard Endpoints
```
GET    /api/dashboard-stats - Get statistics
```

### Room Endpoints
```
GET    /api/rooms                - Get all rooms
POST   /api/rooms                - Add new room
PUT    /api/rooms/<id>/status    - Update room status
```

### Customer Endpoints
```
GET    /api/customers            - Get all customers
POST   /api/customers            - Add new customer
```

### Booking Endpoints
```
GET    /api/bookings                  - Get all bookings
POST   /api/bookings                  - Create booking
POST   /api/bookings/<id>/checkout    - Checkout booking
```

### Bill Endpoints
```
GET    /api/bills        - Get all bills
GET    /api/bills/<id>   - Get specific bill
```

---

## 🎯 11. Use Cases

### Use Case 1: New Guest Check-in
1. Register customer (if new)
2. Check available rooms
3. Select appropriate room type
4. Create booking with dates
5. Confirm booking

### Use Case 2: Guest Check-out
1. Navigate to bookings
2. Find active booking
3. Click checkout
4. Review generated bill
5. Process payment (manual)
6. Complete checkout

### Use Case 3: Room Status Management
1. View all rooms
2. Identify room needing status change
3. Click status toggle button
4. Confirm change
5. Status updated

### Use Case 4: View Business Statistics
1. Login to dashboard
2. View real-time statistics
3. Analyze occupancy rate
4. Plan room availability

---

## 🚀 12. Performance Features

### Optimization
- Minimal database queries
- Efficient data loading
- Cached static assets
- Lightweight framework

### Scalability
- Serverless-ready architecture
- Stateless API design
- Database connection pooling
- Horizontal scaling support

---

## 📈 13. Future Enhancement Ideas

### Planned Features
- [ ] Multi-user support with roles
- [ ] Email notifications
- [ ] SMS alerts
- [ ] Payment gateway integration
- [ ] Advanced reporting
- [ ] Room images
- [ ] Online booking portal
- [ ] Calendar view for bookings
- [ ] Export data to Excel/PDF
- [ ] Backup and restore
- [ ] Multi-language support
- [ ] Dark mode
- [ ] Mobile app

---

## 💡 14. Tips for Users

### Best Practices
1. **Register customers first** before creating bookings
2. **Update room status** immediately after manual changes
3. **Checkout promptly** to free up rooms
4. **Review bills** before finalizing checkout
5. **Keep customer information** up to date

### Common Workflows
- **Daily Operations**: Check dashboard → Review bookings → Process checkouts
- **New Booking**: Check rooms → Register customer (if needed) → Create booking
- **End of Day**: Review bills → Update room statuses → Check statistics

---

**This system is designed to be intuitive and efficient for hotel management operations!** 🏨
