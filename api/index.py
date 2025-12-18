"""
Hotel Management System - Flask Backend
Vercel Serverless Function Compatible
"""

from flask import Flask, request, jsonify, render_template, session, send_from_directory
from flask_cors import CORS
from datetime import datetime, timedelta
import sqlite3
import os
import hashlib
import secrets

app = Flask(__name__, 
            template_folder='../templates',
            static_folder='../static')
app.secret_key = os.environ.get('SECRET_KEY', secrets.token_hex(32))
CORS(app)

# Database path
DB_PATH = '/tmp/hotel.db' if os.environ.get('VERCEL') else 'hotel.db'

# Track if database is initialized
_db_initialized = False

# ==================== DATABASE FUNCTIONS ====================

def get_db():
    """Create database connection"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initialize database with tables and default admin user"""
    conn = get_db()
    cursor = conn.cursor()
    
    # Create users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Create rooms table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS rooms (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            room_number TEXT UNIQUE NOT NULL,
            room_type TEXT NOT NULL,
            price REAL NOT NULL,
            status TEXT DEFAULT 'Available',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Create customers table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS customers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT NOT NULL,
            id_proof TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Create bookings table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS bookings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            room_id INTEGER NOT NULL,
            customer_id INTEGER NOT NULL,
            check_in DATE NOT NULL,
            check_out DATE NOT NULL,
            status TEXT DEFAULT 'Active',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (room_id) REFERENCES rooms (id),
            FOREIGN KEY (customer_id) REFERENCES customers (id)
        )
    ''')
    
    # Create bills table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS bills (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            booking_id INTEGER NOT NULL,
            customer_name TEXT NOT NULL,
            room_number TEXT NOT NULL,
            check_in DATE NOT NULL,
            check_out DATE NOT NULL,
            days INTEGER NOT NULL,
            price_per_day REAL NOT NULL,
            total_amount REAL NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (booking_id) REFERENCES bookings (id)
        )
    ''')
    
    # Insert default admin user (password: admin123)
    hashed_password = hashlib.sha256('admin123'.encode()).hexdigest()
    try:
        cursor.execute('INSERT INTO users (username, password) VALUES (?, ?)', 
                      ('admin', hashed_password))
    except sqlite3.IntegrityError:
        pass  # Admin already exists
    
    # Insert sample rooms if empty
    cursor.execute('SELECT COUNT(*) FROM rooms')
    if cursor.fetchone()[0] == 0:
        sample_rooms = [
            ('101', 'Single', 1000),
            ('102', 'Single', 1000),
            ('201', 'Double', 1500),
            ('202', 'Double', 1500),
            ('301', 'Suite', 2500),
            ('302', 'Suite', 2500),
        ]
        cursor.executemany('INSERT INTO rooms (room_number, room_type, price) VALUES (?, ?, ?)', 
                          sample_rooms)
    
    conn.commit()
    conn.close()

def ensure_db_initialized():
    """Ensure database is initialized (call on first request)"""
    global _db_initialized
    if not _db_initialized:
        try:
            init_db()
            _db_initialized = True
        except Exception as e:
            print(f"Database initialization error: {e}")
            # Don't set flag so it retries next time

@app.before_request
def before_request():
    """Initialize database before first request"""
    ensure_db_initialized()

# ==================== HELPER FUNCTIONS ====================

def hash_password(password):
    """Hash password using SHA-256"""
    return hashlib.sha256(password.encode()).hexdigest()

def calculate_days(check_in, check_out):
    """Calculate number of days between two dates"""
    date_format = "%Y-%m-%d"
    d1 = datetime.strptime(check_in, date_format)
    d2 = datetime.strptime(check_out, date_format)
    return (d2 - d1).days

# ==================== ROUTES - FRONTEND ====================

@app.route('/')
def index():
    """Login page"""
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    """Dashboard page"""
    if 'user_id' not in session:
        return render_template('login.html')
    return render_template('dashboard.html')

@app.route('/rooms')
def rooms_page():
    """Rooms management page"""
    if 'user_id' not in session:
        return render_template('login.html')
    return render_template('rooms.html')

@app.route('/customers')
def customers_page():
    """Customers management page"""
    if 'user_id' not in session:
        return render_template('login.html')
    return render_template('customers.html')

@app.route('/booking')
def booking_page():
    """Booking management page"""
    if 'user_id' not in session:
        return render_template('login.html')
    return render_template('booking.html')

@app.route('/bills')
def bills_page():
    """Bills page"""
    if 'user_id' not in session:
        return render_template('login.html')
    return render_template('bills.html')

# ==================== API ROUTES - AUTHENTICATION ====================

@app.route('/api/login', methods=['POST'])
def login():
    """Admin login"""
    try:
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        
        if not username or not password:
            return jsonify({'success': False, 'message': 'Username and password required'}), 400
        
        hashed_password = hash_password(password)
        
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('SELECT id, username FROM users WHERE username = ? AND password = ?', 
                      (username, hashed_password))
        user = cursor.fetchone()
        conn.close()
        
        if user:
            session['user_id'] = user['id']
            session['username'] = user['username']
            return jsonify({'success': True, 'message': 'Login successful'})
        else:
            return jsonify({'success': False, 'message': 'Invalid credentials'}), 401
            
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/logout', methods=['POST'])
def logout():
    """Logout"""
    session.clear()
    return jsonify({'success': True, 'message': 'Logged out successfully'})

@app.route('/api/check-session', methods=['GET'])
def check_session():
    """Check if user is logged in"""
    if 'user_id' in session:
        return jsonify({'logged_in': True, 'username': session.get('username')})
    return jsonify({'logged_in': False})

# ==================== API ROUTES - DASHBOARD ====================

@app.route('/api/dashboard-stats', methods=['GET'])
def dashboard_stats():
    """Get dashboard statistics"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        
        # Total rooms
        cursor.execute('SELECT COUNT(*) as count FROM rooms')
        total_rooms = cursor.fetchone()['count']
        
        # Available rooms
        cursor.execute("SELECT COUNT(*) as count FROM rooms WHERE status = 'Available'")
        available_rooms = cursor.fetchone()['count']
        
        # Occupied rooms
        cursor.execute("SELECT COUNT(*) as count FROM rooms WHERE status = 'Occupied'")
        occupied_rooms = cursor.fetchone()['count']
        
        # Total bookings
        cursor.execute('SELECT COUNT(*) as count FROM bookings')
        total_bookings = cursor.fetchone()['count']
        
        conn.close()
        
        return jsonify({
            'success': True,
            'stats': {
                'total_rooms': total_rooms,
                'available_rooms': available_rooms,
                'occupied_rooms': occupied_rooms,
                'total_bookings': total_bookings
            }
        })
        
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

# ==================== API ROUTES - ROOMS ====================

@app.route('/api/rooms', methods=['GET'])
def get_rooms():
    """Get all rooms"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM rooms ORDER BY room_number')
        rooms = [dict(row) for row in cursor.fetchall()]
        conn.close()
        
        return jsonify({'success': True, 'rooms': rooms})
        
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/rooms', methods=['POST'])
def add_room():
    """Add new room"""
    try:
        data = request.get_json()
        room_number = data.get('room_number')
        room_type = data.get('room_type')
        price = data.get('price')
        
        if not all([room_number, room_type, price]):
            return jsonify({'success': False, 'message': 'All fields required'}), 400
        
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('INSERT INTO rooms (room_number, room_type, price) VALUES (?, ?, ?)',
                      (room_number, room_type, float(price)))
        conn.commit()
        conn.close()
        
        return jsonify({'success': True, 'message': 'Room added successfully'})
        
    except sqlite3.IntegrityError:
        return jsonify({'success': False, 'message': 'Room number already exists'}), 400
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/rooms/<int:room_id>/status', methods=['PUT'])
def update_room_status(room_id):
    """Update room status"""
    try:
        data = request.get_json()
        status = data.get('status')
        
        if status not in ['Available', 'Occupied']:
            return jsonify({'success': False, 'message': 'Invalid status'}), 400
        
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('UPDATE rooms SET status = ? WHERE id = ?', (status, room_id))
        conn.commit()
        conn.close()
        
        return jsonify({'success': True, 'message': 'Room status updated'})
        
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

# ==================== API ROUTES - CUSTOMERS ====================

@app.route('/api/customers', methods=['GET'])
def get_customers():
    """Get all customers"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM customers ORDER BY created_at DESC')
        customers = [dict(row) for row in cursor.fetchall()]
        conn.close()
        
        return jsonify({'success': True, 'customers': customers})
        
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/customers', methods=['POST'])
def add_customer():
    """Add new customer"""
    try:
        data = request.get_json()
        name = data.get('name')
        phone = data.get('phone')
        id_proof = data.get('id_proof')
        
        if not all([name, phone, id_proof]):
            return jsonify({'success': False, 'message': 'All fields required'}), 400
        
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('INSERT INTO customers (name, phone, id_proof) VALUES (?, ?, ?)',
                      (name, phone, id_proof))
        customer_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return jsonify({'success': True, 'message': 'Customer added successfully', 'customer_id': customer_id})
        
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

# ==================== API ROUTES - BOOKINGS ====================

@app.route('/api/bookings', methods=['GET'])
def get_bookings():
    """Get all bookings with details"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT b.*, c.name as customer_name, c.phone, 
                   r.room_number, r.room_type, r.price
            FROM bookings b
            JOIN customers c ON b.customer_id = c.id
            JOIN rooms r ON b.room_id = r.id
            ORDER BY b.created_at DESC
        ''')
        bookings = [dict(row) for row in cursor.fetchall()]
        conn.close()
        
        return jsonify({'success': True, 'bookings': bookings})
        
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/bookings', methods=['POST'])
def create_booking():
    """Create new booking"""
    try:
        data = request.get_json()
        room_id = data.get('room_id')
        customer_id = data.get('customer_id')
        check_in = data.get('check_in')
        check_out = data.get('check_out')
        
        if not all([room_id, customer_id, check_in, check_out]):
            return jsonify({'success': False, 'message': 'All fields required'}), 400
        
        # Validate dates
        if check_in >= check_out:
            return jsonify({'success': False, 'message': 'Check-out must be after check-in'}), 400
        
        conn = get_db()
        cursor = conn.cursor()
        
        # Check room availability
        cursor.execute('SELECT status FROM rooms WHERE id = ?', (room_id,))
        room = cursor.fetchone()
        
        if not room:
            conn.close()
            return jsonify({'success': False, 'message': 'Room not found'}), 404
        
        if room['status'] == 'Occupied':
            conn.close()
            return jsonify({'success': False, 'message': 'Room is already occupied'}), 400
        
        # Check for overlapping bookings
        cursor.execute('''
            SELECT COUNT(*) as count FROM bookings 
            WHERE room_id = ? AND status = 'Active'
            AND ((check_in <= ? AND check_out >= ?) 
                 OR (check_in <= ? AND check_out >= ?)
                 OR (check_in >= ? AND check_out <= ?))
        ''', (room_id, check_in, check_in, check_out, check_out, check_in, check_out))
        
        if cursor.fetchone()['count'] > 0:
            conn.close()
            return jsonify({'success': False, 'message': 'Room already booked for these dates'}), 400
        
        # Create booking
        cursor.execute('''
            INSERT INTO bookings (room_id, customer_id, check_in, check_out)
            VALUES (?, ?, ?, ?)
        ''', (room_id, customer_id, check_in, check_out))
        
        booking_id = cursor.lastrowid
        
        # Update room status to Occupied
        cursor.execute('UPDATE rooms SET status = ? WHERE id = ?', ('Occupied', room_id))
        
        conn.commit()
        conn.close()
        
        return jsonify({'success': True, 'message': 'Booking created successfully', 'booking_id': booking_id})
        
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/bookings/<int:booking_id>/checkout', methods=['POST'])
def checkout_booking(booking_id):
    """Checkout and generate bill"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        
        # Get booking details
        cursor.execute('''
            SELECT b.*, c.name as customer_name, 
                   r.room_number, r.price
            FROM bookings b
            JOIN customers c ON b.customer_id = c.id
            JOIN rooms r ON b.room_id = r.id
            WHERE b.id = ?
        ''', (booking_id,))
        
        booking = cursor.fetchone()
        
        if not booking:
            conn.close()
            return jsonify({'success': False, 'message': 'Booking not found'}), 404
        
        if booking['status'] == 'Completed':
            conn.close()
            return jsonify({'success': False, 'message': 'Booking already checked out'}), 400
        
        # Calculate bill
        days = calculate_days(booking['check_in'], booking['check_out'])
        if days < 1:
            days = 1  # Minimum 1 day charge
        
        total_amount = days * booking['price']
        
        # Create bill
        cursor.execute('''
            INSERT INTO bills (booking_id, customer_name, room_number, 
                             check_in, check_out, days, price_per_day, total_amount)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (booking_id, booking['customer_name'], booking['room_number'],
              booking['check_in'], booking['check_out'], days, booking['price'], total_amount))
        
        bill_id = cursor.lastrowid
        
        # Update booking status
        cursor.execute('UPDATE bookings SET status = ? WHERE id = ?', ('Completed', booking_id))
        
        # Update room status to Available
        cursor.execute('UPDATE rooms SET status = ? WHERE id = ?', ('Available', booking['room_id']))
        
        conn.commit()
        conn.close()
        
        return jsonify({
            'success': True, 
            'message': 'Checkout successful',
            'bill_id': bill_id,
            'bill': {
                'customer_name': booking['customer_name'],
                'room_number': booking['room_number'],
                'check_in': booking['check_in'],
                'check_out': booking['check_out'],
                'days': days,
                'price_per_day': booking['price'],
                'total_amount': total_amount
            }
        })
        
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

# ==================== API ROUTES - BILLS ====================

@app.route('/api/bills', methods=['GET'])
def get_bills():
    """Get all bills"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM bills ORDER BY created_at DESC')
        bills = [dict(row) for row in cursor.fetchall()]
        conn.close()
        
        return jsonify({'success': True, 'bills': bills})
        
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/bills/<int:bill_id>', methods=['GET'])
def get_bill(bill_id):
    """Get specific bill"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM bills WHERE id = ?', (bill_id,))
        bill = cursor.fetchone()
        conn.close()
        
        if bill:
            return jsonify({'success': True, 'bill': dict(bill)})
        else:
            return jsonify({'success': False, 'message': 'Bill not found'}), 404
        
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

# ==================== STATIC FILES ====================

@app.route('/static/<path:path>')
def send_static(path):
    """Serve static files"""
    return send_from_directory('static', path)

# ==================== ERROR HANDLERS ====================

@app.errorhandler(404)
def not_found(e):
    """Handle 404 errors"""
    return jsonify({'success': False, 'message': 'Endpoint not found'}), 404

@app.errorhandler(500)
def server_error(e):
    """Handle 500 errors"""
    return jsonify({'success': False, 'message': 'Internal server error'}), 500

# ==================== VERCEL HANDLER ====================

# For Vercel serverless - export the app
app = app

# For local development
if __name__ == '__main__':
    app.run(debug=True, port=5000, host='0.0.0.0')
