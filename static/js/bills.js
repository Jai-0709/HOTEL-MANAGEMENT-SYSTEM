/**
 * Bills page JavaScript
 */

document.addEventListener('DOMContentLoaded', () => {
    loadBills();
});

/**
 * Load all bills
 */
async function loadBills() {
    try {
        const response = await fetch(`${API_BASE}/api/bills`);
        const data = await response.json();
        
        if (data.success) {
            displayBills(data.bills);
        }
    } catch (error) {
        console.error('Error loading bills:', error);
        document.getElementById('billsTableBody').innerHTML = 
            '<tr><td colspan="9" class="text-center">Error loading bills</td></tr>';
    }
}

/**
 * Display bills in table
 */
function displayBills(bills) {
    const tbody = document.getElementById('billsTableBody');
    
    if (bills.length === 0) {
        tbody.innerHTML = '<tr><td colspan="9" class="text-center">No bills found</td></tr>';
        return;
    }
    
    tbody.innerHTML = bills.map(bill => `
        <tr>
            <td>${bill.id}</td>
            <td>${bill.customer_name}</td>
            <td>${bill.room_number}</td>
            <td>${formatDateReadable(bill.check_in)}</td>
            <td>${formatDateReadable(bill.check_out)}</td>
            <td>${bill.days}</td>
            <td>${formatCurrency(bill.price_per_day)}</td>
            <td><strong>${formatCurrency(bill.total_amount)}</strong></td>
            <td>${formatDateReadable(bill.created_at)}</td>
        </tr>
    `).join('');
}
