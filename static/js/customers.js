/**
 * Customers page JavaScript
 */

document.addEventListener('DOMContentLoaded', () => {
    loadCustomers();
    
    // Setup form submission
    const customerForm = document.getElementById('customerForm');
    customerForm.addEventListener('submit', handleAddCustomer);
});

/**
 * Load all customers
 */
async function loadCustomers() {
    try {
        const response = await fetch(`${API_BASE}/api/customers`);
        const data = await response.json();
        
        if (data.success) {
            displayCustomers(data.customers);
        }
    } catch (error) {
        console.error('Error loading customers:', error);
        document.getElementById('customersTableBody').innerHTML = 
            '<tr><td colspan="5" class="text-center">Error loading customers</td></tr>';
    }
}

/**
 * Display customers in table
 */
function displayCustomers(customers) {
    const tbody = document.getElementById('customersTableBody');
    
    if (customers.length === 0) {
        tbody.innerHTML = '<tr><td colspan="5" class="text-center">No customers found</td></tr>';
        return;
    }
    
    tbody.innerHTML = customers.map(customer => `
        <tr>
            <td>${customer.id}</td>
            <td>${customer.name}</td>
            <td>${customer.phone}</td>
            <td>${customer.id_proof}</td>
            <td>${formatDateReadable(customer.created_at)}</td>
        </tr>
    `).join('');
}

/**
 * Show add customer form
 */
function showAddCustomerForm() {
    document.getElementById('addCustomerForm').style.display = 'block';
}

/**
 * Hide add customer form
 */
function hideAddCustomerForm() {
    document.getElementById('addCustomerForm').style.display = 'none';
    document.getElementById('customerForm').reset();
}

/**
 * Handle add customer form submission
 */
async function handleAddCustomer(e) {
    e.preventDefault();
    
    const customerData = {
        name: document.getElementById('customerName').value,
        phone: document.getElementById('customerPhone').value,
        id_proof: document.getElementById('customerIdProof').value
    };
    
    try {
        const response = await fetch(`${API_BASE}/api/customers`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(customerData)
        });
        
        const data = await response.json();
        
        if (data.success) {
            showSuccess(data.message);
            hideAddCustomerForm();
            loadCustomers();
        } else {
            alert('Error: ' + data.message);
        }
    } catch (error) {
        console.error('Error adding customer:', error);
        alert('Failed to add customer. Please try again.');
    }
}
