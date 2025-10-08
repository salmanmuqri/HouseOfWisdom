// Tab functionality
function showTab(tabName) {
    // Hide all tab contents
    const tabContents = document.querySelectorAll('.tab-content');
    tabContents.forEach(content => {
        content.classList.remove('active');
    });
    
    // Remove active class from all tab buttons
    const tabButtons = document.querySelectorAll('.tab-button');
    tabButtons.forEach(button => {
        button.classList.remove('active');
    });
    
    // Show selected tab content
    const activeTab = document.getElementById(tabName + '-tab');
    if (activeTab) {
        activeTab.classList.add('active');
    }
    
    // Add active class to clicked button
    if (event && event.target) {
        event.target.classList.add('active');
    }
}

// Auto-hide flash messages
document.addEventListener('DOMContentLoaded', function() {
    // Initialize theme
    const savedTheme = localStorage.getItem('theme') || 'light';
    document.documentElement.setAttribute('data-theme', savedTheme);
    
    const flashMessages = document.querySelectorAll('.flash-message');
    flashMessages.forEach(message => {
        setTimeout(() => {
            if (message.parentNode) {
                message.style.opacity = '0';
                setTimeout(() => {
                    message.remove();
                }, 300);
            }
        }, 5000);
    });
});

// Theme toggle functionality
function toggleTheme() {
    const currentTheme = document.documentElement.getAttribute('data-theme');
    const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
    
    document.documentElement.setAttribute('data-theme', newTheme);
    localStorage.setItem('theme', newTheme);
}

// Utility functions for date handling (fallback for templates)
window.formatDateTime = function(datetimeString) {
    if (!datetimeString) return '-';
    try {
        // Parse the datetime string
        let dt;
        if (datetimeString.includes('.')) {
            dt = new Date(datetimeString.replace(' ', 'T'));
        } else {
            dt = new Date(datetimeString.replace(' ', 'T'));
        }
        
        // Add IST offset (UTC+5:30)
        dt.setHours(dt.getHours() + 5);
        dt.setMinutes(dt.getMinutes() + 30);
        
        const day = String(dt.getDate()).padStart(2, '0');
        const month = String(dt.getMonth() + 1).padStart(2, '0');
        const year = dt.getFullYear();
        let hours = dt.getHours();
        const ampm = hours >= 12 ? 'PM' : 'AM';
        hours = hours % 12;
        hours = hours ? hours : 12; // 0 should be 12
        const hoursStr = String(hours).padStart(2, '0');
        const minutes = String(dt.getMinutes()).padStart(2, '0');
        return `${day}-${month}-${year} ${hoursStr}:${minutes} ${ampm}`;
    } catch {
        return datetimeString;
    }
};

window.formatDate = function(dateString) {
    if (!dateString) return '-';
    try {
        const dt = new Date(dateString + 'T00:00:00');
        const day = String(dt.getDate()).padStart(2, '0');
        const month = String(dt.getMonth() + 1).padStart(2, '0');
        const year = dt.getFullYear();
        return `${day}-${month}-${year}`;
    } catch {
        return dateString;
    }
};

window.formatTimeOnly = function(datetimeString) {
    if (!datetimeString) return '-';
    try {
        // Parse the datetime string
        let dt;
        if (datetimeString.includes('.')) {
            dt = new Date(datetimeString.replace(' ', 'T'));
        } else {
            dt = new Date(datetimeString.replace(' ', 'T'));
        }
        
        // Add IST offset (UTC+5:30)
        dt.setHours(dt.getHours() + 5);
        dt.setMinutes(dt.getMinutes() + 30);
        
        let hours = dt.getHours();
        const ampm = hours >= 12 ? 'PM' : 'AM';
        hours = hours % 12;
        hours = hours ? hours : 12; // 0 should be 12
        const hoursStr = String(hours).padStart(2, '0');
        const minutes = String(dt.getMinutes()).padStart(2, '0');
        return `${hoursStr}:${minutes} ${ampm}`;
    } catch {
        return dateString;
    }
};

window.dateDiffDays = function(dateString) {
    const today = new Date();
    const targetDate = new Date(dateString);
    const diffTime = targetDate - today;
    const diffDays = Math.ceil(diffTime / (1000 * 60 * 60 * 24));
    return diffDays;
};

// Function to calculate transaction status
window.getTransactionStatus = function(dueDate) {
    const due = new Date(dueDate);
    const today = new Date();
    const diffTime = due - today;
    const diffDays = Math.ceil(diffTime / (1000 * 60 * 60 * 24));
    
    if (diffDays < 0) {
        return {
            text: Math.abs(diffDays) + ' days overdue',
            class: 'overdue'
        };
    } else if (diffDays === 0) {
        return {
            text: 'Due today',
            class: 'due-soon'
        };
    } else if (diffDays <= 2) {
        return {
            text: 'Due in ' + diffDays + ' days',
            class: 'due-soon'
        };
    } else {
        return {
            text: 'Active',
            class: 'active'
        };
    }
};