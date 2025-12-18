/**
 * Dashboard page JavaScript
 */

document.addEventListener('DOMContentLoaded', () => {
    loadDashboardStats();
});

/**
 * Load dashboard statistics
 */
async function loadDashboardStats() {
    try {
        const response = await fetch(`${API_BASE}/api/dashboard-stats`);
        const data = await response.json();
        
        if (data.success) {
            const stats = data.stats;
            
            // Update stat cards
            document.getElementById('totalRooms').textContent = stats.total_rooms;
            document.getElementById('availableRooms').textContent = stats.available_rooms;
            document.getElementById('occupiedRooms').textContent = stats.occupied_rooms;
            document.getElementById('totalBookings').textContent = stats.total_bookings;
        }
    } catch (error) {
        console.error('Error loading dashboard stats:', error);
    }
}
