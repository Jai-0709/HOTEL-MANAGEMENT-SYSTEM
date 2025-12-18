# 🧪 Testing Guide - Hotel Management System

## Complete Testing Checklist

Use this guide to thoroughly test all features before deployment.

---

## 🔐 1. Authentication Testing

### Test Case 1.1: Successful Login
**Steps:**
1. Navigate to `http://localhost:5000`
2. Enter username: `admin`
3. Enter password: `admin123`
4. Click "Login"

**Expected Result:**
- ✅ Redirected to dashboard
- ✅ No error messages
- ✅ Session created

### Test Case 1.2: Failed Login - Wrong Password
**Steps:**
1. Navigate to login page
2. Enter username: `admin`
3. Enter password: `wrongpassword`
4. Click "Login"

**Expected Result:**
- ✅ Error message displayed: "Invalid credentials"
- ✅ Remain on login page
- ✅ No redirect

### Test Case 1.3: Failed Login - Empty Fields
**Steps:**
1. Navigate to login page
2. Leave fields empty
3. Click "Login"

**Expected Result:**
- ✅ Browser validation prevents submission
- ✅ "Please fill out this field" message

### Test Case 1.4: Session Persistence
**Steps:**
1. Login successfully
2. Navigate to different pages
3. Refresh browser

**Expected Result:**
- ✅ Remain logged in
- ✅ No redirect to login
- ✅ Username displayed

### Test Case 1.5: Logout
**Steps:**
1. Login successfully
2. Click "🚪 Logout" in sidebar

**Expected Result:**
- ✅ Redirected to login page
- ✅ Session cleared
- ✅ Cannot access protected pages

### Test Case 1.6: Protected Routes
**Steps:**
1. Without logging in, try to access: `/dashboard`

**Expected Result:**
- ✅ Redirected to login page
- ✅ Cannot access protected content

---

## 📊 2. Dashboard Testing

### Test Case 2.1: Statistics Display
**Steps:**
1. Login and view dashboard

**Expected Result:**
- ✅ Total Rooms count displayed
- ✅ Available Rooms count displayed
- ✅ Occupied Rooms count displayed
- ✅ Total Bookings count displayed
- ✅ All numbers are accurate

### Test Case 2.2: Statistics Update
**Steps:**
1. Note current statistics
2. Add a new room
3. Return to dashboard

**Expected Result:**
- ✅ Total Rooms count increased by 1
- ✅ Available Rooms count increased by 1

### Test Case 2.3: Quick Actions
**Steps:**
1. Click "New Booking" button
2. Click "Manage Rooms" button
3. Click "View Customers" button

**Expected Result:**
- ✅ Each button navigates to correct page
- ✅ No errors

---

## 🛏️ 3. Room Management Testing

### Test Case 3.1: View Rooms
**Steps:**
1. Navigate to Rooms page

**Expected Result:**
- ✅ Table displays with sample rooms
- ✅ Columns: Room Number, Type, Price, Status, Actions
- ✅ Status badges colored correctly

### Test Case 3.2: Add Room - Success
**Steps:**
1. Click "+ Add Room"
2. Enter Room Number: `401`
3. Select Type: `Suite`
4. Enter Price: `2500`
5. Click "Add Room"

**Expected Result:**
- ✅ Success message displayed
- ✅ Form hidden
- ✅ New room appears in table
- ✅ Status is "Available"

### Test Case 3.3: Add Room - Duplicate Number
**Steps:**
1. Click "+ Add Room"
2. Enter existing room number (e.g., `101`)
3. Fill other fields
4. Click "Add Room"

**Expected Result:**
- ✅ Error message: "Room number already exists"
- ✅ Room not added to table

### Test Case 3.4: Add Room - Empty Fields
**Steps:**
1. Click "+ Add Room"
2. Leave fields empty
3. Click "Add Room"

**Expected Result:**
- ✅ Browser validation prevents submission
- ✅ Required field messages shown

### Test Case 3.5: Add Room - Invalid Price
**Steps:**
1. Click "+ Add Room"
2. Enter negative price or text
3. Try to submit

**Expected Result:**
- ✅ Browser validation prevents invalid input
- ✅ Only numbers accepted

### Test Case 3.6: Update Room Status - Available to Occupied
**Steps:**
1. Find an Available room
2. Click "Mark Occupied"

**Expected Result:**
- ✅ Success message displayed
- ✅ Status badge changes to "Occupied" (red)
- ✅ Button changes to "Mark Available"

### Test Case 3.7: Update Room Status - Occupied to Available
**Steps:**
1. Find an Occupied room
2. Click "Mark Available"

**Expected Result:**
- ✅ Success message displayed
- ✅ Status badge changes to "Available" (green)
- ✅ Button changes to "Mark Occupied"

### Test Case 3.8: Cancel Add Room
**Steps:**
1. Click "+ Add Room"
2. Fill in some fields
3. Click "Cancel"

**Expected Result:**
- ✅ Form hidden
- ✅ No room added
- ✅ Fields cleared

---

## 👥 4. Customer Management Testing

### Test Case 4.1: View Customers
**Steps:**
1. Navigate to Customers page

**Expected Result:**
- ✅ Table displays (may be empty initially)
- ✅ Columns: ID, Name, Phone, ID Proof, Registered On

### Test Case 4.2: Add Customer - Success
**Steps:**
1. Click "+ Add Customer"
2. Enter Name: `John Doe`
3. Enter Phone: `9876543210`
4. Enter ID Proof: `Aadhar-123456`
5. Click "Add Customer"

**Expected Result:**
- ✅ Success message displayed
- ✅ Form hidden
- ✅ Customer appears in table
- ✅ Auto-generated ID
- ✅ Current date shown

### Test Case 4.3: Add Customer - Empty Fields
**Steps:**
1. Click "+ Add Customer"
2. Leave fields empty
3. Click "Add Customer"

**Expected Result:**
- ✅ Browser validation prevents submission
- ✅ Required field messages

### Test Case 4.4: Add Multiple Customers
**Steps:**
1. Add customer: `Jane Smith`, `9123456789`, `Passport-ABC123`
2. Add customer: `Bob Wilson`, `9234567890`, `DL-XYZ789`

**Expected Result:**
- ✅ All customers added successfully
- ✅ Sequential IDs assigned
- ✅ All visible in table

### Test Case 4.5: Cancel Add Customer
**Steps:**
1. Click "+ Add Customer"
2. Fill in fields
3. Click "Cancel"

**Expected Result:**
- ✅ Form hidden
- ✅ No customer added
- ✅ Fields cleared

---

## 📅 5. Booking Management Testing

### Test Case 5.1: View Bookings
**Steps:**
1. Navigate to Bookings page

**Expected Result:**
- ✅ Table displays (may be empty initially)
- ✅ Columns: Booking ID, Customer, Phone, Room, Type, Check-in, Check-out, Status, Actions

### Test Case 5.2: Create Booking - Success
**Prerequisites:** At least one available room and one customer

**Steps:**
1. Click "+ New Booking"
2. Select Room: `101 - Single (₹1000/day)`
3. Select Customer: `John Doe - 9876543210`
4. Check-in Date: Tomorrow's date
5. Check-out Date: Day after tomorrow
6. Click "Create Booking"

**Expected Result:**
- ✅ Success message displayed
- ✅ Form hidden
- ✅ Booking appears in table with "Active" status
- ✅ Room status changes to "Occupied"
- ✅ Dashboard statistics updated

### Test Case 5.3: Create Booking - Invalid Dates
**Steps:**
1. Click "+ New Booking"
2. Select room and customer
3. Check-in: Tomorrow
4. Check-out: Today (before check-in)
5. Click "Create Booking"

**Expected Result:**
- ✅ Error message: "Check-out must be after check-in"
- ✅ Booking not created

### Test Case 5.4: Create Booking - Occupied Room
**Steps:**
1. Click "+ New Booking"
2. Try to select an occupied room

**Expected Result:**
- ✅ Occupied rooms not shown in dropdown
- ✅ Only available rooms listed

### Test Case 5.5: Create Booking - No Customers
**Prerequisites:** No customers in database

**Steps:**
1. Click "+ New Booking"
2. Check customer dropdown

**Expected Result:**
- ✅ Message: "No customers found"
- ✅ Cannot proceed with booking

### Test Case 5.6: Create Booking - No Available Rooms
**Prerequisites:** All rooms occupied

**Steps:**
1. Click "+ New Booking"
2. Check room dropdown

**Expected Result:**
- ✅ Message: "No rooms available"
- ✅ Cannot proceed with booking

### Test Case 5.7: Checkout Booking - Success
**Prerequisites:** At least one active booking

**Steps:**
1. Find an active booking
2. Click "Checkout"
3. Confirm in dialog

**Expected Result:**
- ✅ Bill modal appears
- ✅ All details correct:
  - Customer name
  - Room number
  - Check-in and check-out dates
  - Number of days calculated correctly
  - Price per day shown
  - Total amount = days × price
- ✅ Booking status changes to "Completed"
- ✅ Room status changes to "Available"
- ✅ Bill saved in database

### Test Case 5.8: Checkout Booking - Cancel
**Steps:**
1. Find an active booking
2. Click "Checkout"
3. Click "Cancel" in confirmation

**Expected Result:**
- ✅ No checkout performed
- ✅ Booking remains active

### Test Case 5.9: View Completed Booking
**Steps:**
1. Find a completed booking in table

**Expected Result:**
- ✅ Status shows "Completed" (green badge)
- ✅ Actions column shows "Completed" text (not button)
- ✅ Cannot checkout again

### Test Case 5.10: Bill Modal - Close
**Steps:**
1. Checkout a booking
2. Click "Close" in bill modal

**Expected Result:**
- ✅ Modal closes
- ✅ Return to bookings page
- ✅ Table updated

### Test Case 5.11: Bill Calculation - Single Day
**Steps:**
1. Create booking with same check-in and check-out date

**Expected Result:**
- ✅ Minimum 1 day charged
- ✅ Total = 1 × price per day

### Test Case 5.12: Bill Calculation - Multiple Days
**Steps:**
1. Create booking: Check-in Dec 18, Check-out Dec 23

**Expected Result:**
- ✅ Days = 5
- ✅ Total = 5 × price per day

---

## 💰 6. Bills Testing

### Test Case 6.1: View Bills
**Prerequisites:** At least one checkout completed

**Steps:**
1. Navigate to Bills page

**Expected Result:**
- ✅ Table displays all bills
- ✅ Columns: Bill ID, Customer Name, Room Number, Check-in, Check-out, Days, Price/Day, Total Amount, Date
- ✅ All amounts formatted with ₹ symbol
- ✅ Newest bills first

### Test Case 6.2: Bill Details Accuracy
**Steps:**
1. Compare bill with original booking

**Expected Result:**
- ✅ Customer name matches
- ✅ Room number matches
- ✅ Dates match
- ✅ Calculation correct
- ✅ Bill date is checkout date

### Test Case 6.3: Multiple Bills
**Steps:**
1. Checkout multiple bookings
2. View bills page

**Expected Result:**
- ✅ All bills displayed
- ✅ Unique bill IDs
- ✅ Chronological order

---

## 🎨 7. UI/UX Testing

### Test Case 7.1: Responsive Design - Desktop
**Steps:**
1. View on desktop (> 768px width)

**Expected Result:**
- ✅ Sidebar visible on left
- ✅ Multi-column layouts
- ✅ Tables fit screen
- ✅ All elements properly aligned

### Test Case 7.2: Responsive Design - Tablet
**Steps:**
1. Resize browser to 768px width

**Expected Result:**
- ✅ Layout adjusts
- ✅ Sidebar narrower
- ✅ Tables remain readable

### Test Case 7.3: Responsive Design - Mobile
**Steps:**
1. Resize browser to 576px width

**Expected Result:**
- ✅ Single-column layout
- ✅ Forms stack vertically
- ✅ Tables scrollable
- ✅ Buttons full-width

### Test Case 7.4: Navigation
**Steps:**
1. Click each sidebar link

**Expected Result:**
- ✅ Correct page loads
- ✅ Active indicator updates
- ✅ No broken links

### Test Case 7.5: Form Validation Visual Feedback
**Steps:**
1. Try to submit empty form

**Expected Result:**
- ✅ Required fields highlighted
- ✅ Error messages clear
- ✅ Focus on first error

### Test Case 7.6: Button States
**Steps:**
1. Hover over buttons
2. Click buttons

**Expected Result:**
- ✅ Hover effect visible
- ✅ Click feedback
- ✅ Disabled state when appropriate

### Test Case 7.7: Loading States
**Steps:**
1. Observe when data is loading

**Expected Result:**
- ✅ "Loading..." text shown
- ✅ No blank screens
- ✅ Smooth transitions

---

## 🔒 8. Security Testing

### Test Case 8.1: SQL Injection Prevention
**Steps:**
1. Try entering: `'; DROP TABLE rooms; --` in room number field

**Expected Result:**
- ✅ Treated as literal text
- ✅ No database damage
- ✅ Proper error handling

### Test Case 8.2: XSS Prevention
**Steps:**
1. Try entering: `<script>alert('XSS')</script>` in customer name

**Expected Result:**
- ✅ Displayed as text, not executed
- ✅ No alert popup
- ✅ Properly escaped

### Test Case 8.3: Session Hijacking Prevention
**Steps:**
1. Login
2. Copy session cookie
3. Logout
4. Try to use copied cookie

**Expected Result:**
- ✅ Session invalidated
- ✅ Cannot access protected pages

---

## 🌐 9. Browser Compatibility Testing

### Test Case 9.1: Chrome
**Steps:**
1. Test all features in Chrome

**Expected Result:**
- ✅ All features work
- ✅ No console errors
- ✅ Proper rendering

### Test Case 9.2: Firefox
**Steps:**
1. Test all features in Firefox

**Expected Result:**
- ✅ All features work
- ✅ No console errors
- ✅ Proper rendering

### Test Case 9.3: Edge
**Steps:**
1. Test all features in Edge

**Expected Result:**
- ✅ All features work
- ✅ No console errors
- ✅ Proper rendering

### Test Case 9.4: Safari (if available)
**Steps:**
1. Test all features in Safari

**Expected Result:**
- ✅ All features work
- ✅ No console errors
- ✅ Proper rendering

---

## ⚡ 10. Performance Testing

### Test Case 10.1: Page Load Time
**Steps:**
1. Measure time to load each page

**Expected Result:**
- ✅ Pages load in < 2 seconds
- ✅ No significant delays

### Test Case 10.2: Large Dataset
**Steps:**
1. Add 50+ rooms
2. Add 50+ customers
3. Create 50+ bookings
4. Test page performance

**Expected Result:**
- ✅ Tables render smoothly
- ✅ No lag in UI
- ✅ Scrolling smooth

### Test Case 10.3: Concurrent Operations
**Steps:**
1. Open multiple tabs
2. Perform operations simultaneously

**Expected Result:**
- ✅ No conflicts
- ✅ Data consistency maintained

---

## 📋 Testing Checklist Summary

### Before Local Testing
- [ ] Dependencies installed
- [ ] Application starts without errors
- [ ] Database initializes

### Authentication
- [ ] Login works
- [ ] Logout works
- [ ] Session persists
- [ ] Protected routes work

### Dashboard
- [ ] Statistics display correctly
- [ ] Statistics update on changes
- [ ] Quick actions work

### Rooms
- [ ] View rooms
- [ ] Add room
- [ ] Update status
- [ ] Validation works

### Customers
- [ ] View customers
- [ ] Add customer
- [ ] Validation works

### Bookings
- [ ] View bookings
- [ ] Create booking
- [ ] Checkout works
- [ ] Bill generation correct
- [ ] Date validation works

### Bills
- [ ] View bills
- [ ] Calculations correct
- [ ] All data accurate

### UI/UX
- [ ] Responsive on all screen sizes
- [ ] Navigation works
- [ ] Forms validate
- [ ] Buttons work

### Security
- [ ] SQL injection prevented
- [ ] XSS prevented
- [ ] Sessions secure

### Performance
- [ ] Pages load quickly
- [ ] Handles large datasets
- [ ] No memory leaks

---

## 🐛 Bug Reporting Template

When you find a bug, document it:

```
**Bug Title:** [Short description]

**Severity:** Critical / High / Medium / Low

**Steps to Reproduce:**
1. Step 1
2. Step 2
3. Step 3

**Expected Result:**
What should happen

**Actual Result:**
What actually happened

**Screenshots:**
[If applicable]

**Browser/Environment:**
Browser: Chrome 120
OS: Windows 11
```

---

## ✅ Final Pre-Deployment Checklist

- [ ] All test cases passed
- [ ] No console errors
- [ ] No browser warnings
- [ ] All features working
- [ ] Data persists correctly
- [ ] UI looks professional
- [ ] Responsive on all devices
- [ ] Security measures in place
- [ ] Documentation complete
- [ ] Ready for deployment

---

**Once all tests pass, you're ready to deploy! 🚀**
