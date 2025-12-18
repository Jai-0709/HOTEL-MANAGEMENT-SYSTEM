/**
 * Rooms page JavaScript
 */

document.addEventListener('DOMContentLoaded', () => {
    loadRooms();
    
    // Setup form submission
    const roomForm = document.getElementById('roomForm');
    roomForm.addEventListener('submit', handleAddRoom);
});

/**
 * Load all rooms
 */
async function loadRooms() {
    try {
        const response = await fetch(`${API_BASE}/api/rooms`);
        const data = await response.json();
        
        if (data.success) {
            displayRooms(data.rooms);
        }
    } catch (error) {
        console.error('Error loading rooms:', error);
        document.getElementById('roomsTableBody').innerHTML = 
            '<tr><td colspan="5" class="text-center">Error loading rooms</td></tr>';
    }
}

/**
 * Display rooms in table
 */
function displayRooms(rooms) {
    const tbody = document.getElementById('roomsTableBody');
    
    if (rooms.length === 0) {
        tbody.innerHTML = '<tr><td colspan="5" class="text-center">No rooms found</td></tr>';
        return;
    }
    
    tbody.innerHTML = rooms.map(room => `
        <tr>
            <td>${room.room_number}</td>
            <td>${room.room_type}</td>
            <td>${formatCurrency(room.price)}</td>
            <td>${getStatusBadge(room.status)}</td>
            <td>
                ${room.status === 'Available' 
                    ? `<button class="btn btn-sm btn-danger" onclick="updateRoomStatus(${room.id}, 'Occupied')">Mark Occupied</button>`
                    : `<button class="btn btn-sm btn-success" onclick="updateRoomStatus(${room.id}, 'Available')">Mark Available</button>`
                }
            </td>
        </tr>
    `).join('');
}

/**
 * Show add room form
 */
function showAddRoomForm() {
    document.getElementById('addRoomForm').style.display = 'block';
}

/**
 * Hide add room form
 */
function hideAddRoomForm() {
    document.getElementById('addRoomForm').style.display = 'none';
    document.getElementById('roomForm').reset();
}

/**
 * Handle add room form submission
 */
async function handleAddRoom(e) {
    e.preventDefault();
    
    const roomData = {
        room_number: document.getElementById('roomNumber').value,
        room_type: document.getElementById('roomType').value,
        price: document.getElementById('price').value
    };
    
    try {
        const response = await fetch(`${API_BASE}/api/rooms`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(roomData)
        });
        
        const data = await response.json();
        
        if (data.success) {
            showSuccess(data.message);
            hideAddRoomForm();
            loadRooms();
        } else {
            alert('Error: ' + data.message);
        }
    } catch (error) {
        console.error('Error adding room:', error);
        alert('Failed to add room. Please try again.');
    }
}

/**
 * Update room status
 */
async function updateRoomStatus(roomId, status) {
    try {
        const response = await fetch(`${API_BASE}/api/rooms/${roomId}/status`, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ status })
        });
        
        const data = await response.json();
        
        if (data.success) {
            showSuccess(data.message);
            loadRooms();
        } else {
            alert('Error: ' + data.message);
        }
    } catch (error) {
        console.error('Error updating room status:', error);
        alert('Failed to update room status. Please try again.');
    }
}
