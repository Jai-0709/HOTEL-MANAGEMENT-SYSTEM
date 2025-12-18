/**
 * Booking page JavaScript
 */

document.addEventListener('DOMContentLoaded', () => {
    loadBookings();
    
    // Setup form submission
    const bookingForm = document.getElementById('bookingForm');
    bookingForm.addEventListener('submit', handleCreateBooking);
    
    // Set minimum date to today
    const today = new Date().toISOString().split('T')[0];
    document.getElementById('checkInDate').setAttribute('min', today);
    document.getElementById('checkOutDate').setAttribute('min', today);
});

/**
 * Load all bookings
 */
async function loadBookings() {
    try {
        const response = await fetch(`${API_BASE}/api/bookings`);
        const data = await response.json();
        
        if (data.success) {
            displayBookings(data.bookings);
        }
    } catch (error) {
        console.error('Error loading bookings:', error);
        document.getElementById('bookingsTableBody').innerHTML = 
            '<tr><td colspan="9" class="text-center">Error loading bookings</td></tr>';
    }
}

/**
 * Display bookings in table
 */
function displayBookings(bookings) {
    const tbody = document.getElementById('bookingsTableBody');
    
    if (bookings.length === 0) {
        tbody.innerHTML = '<tr><td colspan="9" class="text-center">No bookings found</td></tr>';
        return;
    }
    
    tbody.innerHTML = bookings.map(booking => `
        <tr>
            <td>${booking.id}</td>
            <td>${booking.customer_name}</td>
            <td>${booking.phone}</td>
            <td>${booking.room_number}</td>
            <td>${booking.room_type}</td>
            <td>${formatDateReadable(booking.check_in)}</td>
            <td>${formatDateReadable(booking.check_out)}</td>
            <td>${getStatusBadge(booking.status)}</td>
            <td>
                ${booking.status === 'Active' 
                    ? `<button class="btn btn-sm btn-success" onclick="checkoutBooking(${booking.id})">Checkout</button>`
                    : '<span class="text-muted">Completed</span>'
                }
            </td>
        </tr>
    `).join('');
}

/**
 * Show add booking form and load rooms/customers
 */
async function showAddBookingForm() {
    document.getElementById('addBookingForm').style.display = 'block';
    await loadAvailableRooms();
    await loadCustomersForBooking();
}

/**
 * Hide add booking form
 */
function hideAddBookingForm() {
    document.getElementById('addBookingForm').style.display = 'none';
    document.getElementById('bookingForm').reset();
}

/**
 * Load available rooms for booking
 */
async function loadAvailableRooms() {
    try {
        const response = await fetch(`${API_BASE}/api/rooms`);
        const data = await response.json();
        
        if (data.success) {
            const roomSelect = document.getElementById('bookingRoom');
            const availableRooms = data.rooms.filter(room => room.status === 'Available');
            
            if (availableRooms.length === 0) {
                roomSelect.innerHTML = '<option value="">No rooms available</option>';
            } else {
                roomSelect.innerHTML = '<option value="">Select Room</option>' +
                    availableRooms.map(room => 
                        `<option value="${room.id}">${room.room_number} - ${room.room_type} (₹${room.price}/day)</option>`
                    ).join('');
            }
        }
    } catch (error) {
        console.error('Error loading rooms:', error);
    }
}

/**
 * Load customers for booking
 */
async function loadCustomersForBooking() {
    try {
        const response = await fetch(`${API_BASE}/api/customers`);
        const data = await response.json();
        
        if (data.success) {
            const customerSelect = document.getElementById('bookingCustomer');
            
            if (data.customers.length === 0) {
                customerSelect.innerHTML = '<option value="">No customers found</option>';
            } else {
                customerSelect.innerHTML = '<option value="">Select Customer</option>' +
                    data.customers.map(customer => 
                        `<option value="${customer.id}">${customer.name} - ${customer.phone}</option>`
                    ).join('');
            }
        }
    } catch (error) {
        console.error('Error loading customers:', error);
    }
}

/**
 * Handle create booking form submission
 */
async function handleCreateBooking(e) {
    e.preventDefault();
    
    const bookingData = {
        room_id: document.getElementById('bookingRoom').value,
        customer_id: document.getElementById('bookingCustomer').value,
        check_in: document.getElementById('checkInDate').value,
        check_out: document.getElementById('checkOutDate').value
    };
    
    try {
        const response = await fetch(`${API_BASE}/api/bookings`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(bookingData)
        });
        
        const data = await response.json();
        
        if (data.success) {
            showSuccess(data.message);
            hideAddBookingForm();
            loadBookings();
        } else {
            alert('Error: ' + data.message);
        }
    } catch (error) {
        console.error('Error creating booking:', error);
        alert('Failed to create booking. Please try again.');
    }
}

/**
 * Checkout booking and generate bill
 */
async function checkoutBooking(bookingId) {
    if (!confirm('Are you sure you want to checkout this booking?')) {
        return;
    }
    
    try {
        const response = await fetch(`${API_BASE}/api/bookings/${bookingId}/checkout`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            }
        });
        
        const data = await response.json();
        
        if (data.success) {
            showBillModal(data.bill);
            loadBookings();
        } else {
            alert('Error: ' + data.message);
        }
    } catch (error) {
        console.error('Error checking out:', error);
        alert('Failed to checkout. Please try again.');
    }
}

/**
 * Show bill modal
 */
function showBillModal(bill) {
    const modal = document.getElementById('checkoutModal');
    const billDetails = document.getElementById('billDetails');
    
    billDetails.innerHTML = `
        <div class="bill-info">
            <h3 style="margin-bottom: 20px; text-align: center;">Bill Generated Successfully</h3>
            <div class="bill-row">
                <span class="bill-label">Customer Name:</span>
                <span class="bill-value">${bill.customer_name}</span>
            </div>
            <div class="bill-row">
                <span class="bill-label">Room Number:</span>
                <span class="bill-value">${bill.room_number}</span>
            </div>
            <div class="bill-row">
                <span class="bill-label">Check-in Date:</span>
                <span class="bill-value">${formatDateReadable(bill.check_in)}</span>
            </div>
            <div class="bill-row">
                <span class="bill-label">Check-out Date:</span>
                <span class="bill-value">${formatDateReadable(bill.check_out)}</span>
            </div>
            <div class="bill-row">
                <span class="bill-label">Number of Days:</span>
                <span class="bill-value">${bill.days}</span>
            </div>
            <div class="bill-row">
                <span class="bill-label">Price per Day:</span>
                <span class="bill-value">${formatCurrency(bill.price_per_day)}</span>
            </div>
            <div class="bill-row">
                <span class="bill-label">Total Amount:</span>
                <span class="bill-value">${formatCurrency(bill.total_amount)}</span>
            </div>
        </div>
        <div style="text-align: center;">
            <button class="btn btn-primary" onclick="closeCheckoutModal()">Close</button>
        </div>
    `;
    
    modal.classList.add('show');
}

/**
 * Close checkout modal
 */
function closeCheckoutModal() {
    const modal = document.getElementById('checkoutModal');
    modal.classList.remove('show');
}

// Close modal when clicking outside
window.onclick = function(event) {
    const modal = document.getElementById('checkoutModal');
    if (event.target === modal) {
        closeCheckoutModal();
    }
}
