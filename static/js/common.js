/**
 * Common JavaScript functions used across all pages
 */

// API base URL
const API_BASE = '';

// Check session on page load
document.addEventListener('DOMContentLoaded', async () => {
    // Check if user is logged in (except on login page)
    if (!window.location.pathname.includes('login') && window.location.pathname !== '/') {
        const isLoggedIn = await checkSession();
        if (!isLoggedIn) {
            window.location.href = '/';
        }
    }
    
    // Setup logout button
    const logoutBtn = document.getElementById('logoutBtn');
    if (logoutBtn) {
        logoutBtn.addEventListener('click', logout);
    }
});

/**
 * Check if user is logged in
 */
async function checkSession() {
    try {
        const response = await fetch(`${API_BASE}/api/check-session`);
        const data = await response.json();
        
        if (data.logged_in) {
            // Update username display if element exists
            const usernameEl = document.getElementById('username');
            if (usernameEl) {
                usernameEl.textContent = data.username;
            }
            return true;
        }
        return false;
    } catch (error) {
        console.error('Session check error:', error);
        return false;
    }
}

/**
 * Logout function
 */
async function logout(e) {
    e.preventDefault();
    
    try {
        const response = await fetch(`${API_BASE}/api/logout`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            }
        });
        
        if (response.ok) {
            window.location.href = '/';
        }
    } catch (error) {
        console.error('Logout error:', error);
        alert('Logout failed. Please try again.');
    }
}

/**
 * Show error message
 */
function showError(elementId, message) {
    const errorEl = document.getElementById(elementId);
    if (errorEl) {
        errorEl.textContent = message;
        errorEl.classList.add('show');
        
        // Hide after 5 seconds
        setTimeout(() => {
            errorEl.classList.remove('show');
        }, 5000);
    }
}

/**
 * Show success message (using alert for simplicity)
 */
function showSuccess(message) {
    alert(message);
}

/**
 * Format date to YYYY-MM-DD
 */
function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toISOString().split('T')[0];
}

/**
 * Format date to readable format
 */
function formatDateReadable(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString('en-IN', {
        year: 'numeric',
        month: 'short',
        day: 'numeric'
    });
}

/**
 * Format currency
 */
function formatCurrency(amount) {
    return '₹' + parseFloat(amount).toFixed(2);
}

/**
 * Get status badge HTML
 */
function getStatusBadge(status) {
    const statusMap = {
        'Available': 'badge-success',
        'Occupied': 'badge-danger',
        'Active': 'badge-info',
        'Completed': 'badge-success'
    };
    
    const badgeClass = statusMap[status] || 'badge-warning';
    return `<span class="badge ${badgeClass}">${status}</span>`;
}
