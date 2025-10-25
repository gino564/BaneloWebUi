from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from datetime import datetime, timedelta

@login_required
def dashboard_view(request):
    return render(request, 'dashboard/dashboard.html')

@login_required
def inventory_view(request):
    # Sample inventory data (will be replaced with database later)
    products = [
        {
            'id': 1,
            'name': 'Brownies',
            'price': 60.0,
            'category': 'Pastry',
            'stock': 20,
            'image': '🧁'
        },
        {
            'id': 2,
            'name': 'Spanish Latte',
            'price': 75.0,
            'category': 'Beverage',
            'stock': 50,
            'image': '☕'
        },
        {
            'id': 3,
            'name': 'Matcha Latte',
            'price': 80.0,
            'category': 'Beverage',
            'stock': 30,
            'image': '🍵'
        },
        {
            'id': 4,
            'name': 'Oatmeal Cookies',
            'price': 60.0,
            'category': 'Pastry',
            'stock': 15,
            'image': '🍪'
        },
        {
            'id': 5,
            'name': 'Cappuccino',
            'price': 70.0,
            'category': 'Beverage',
            'stock': 45,
            'image': '☕'
        },
        {
            'id': 6,
            'name': 'Espresso',
            'price': 65.0,
            'category': 'Beverage',
            'stock': 60,
            'image': '☕'
        },
    ]
    
    context = {'products': products}
    return render(request, 'dashboard/inventory.html', context)

@login_required
def settings_view(request):
    context = {'user': request.user}
    return render(request, 'dashboard/settings.html', context)

@login_required
def sales_view(request):
    # Sample sales data (will be replaced with database later)
    today = datetime.now()
    sales_data = [
        {
            'id': 1,
            'date': (today - timedelta(days=0)).strftime('%Y-%m-%d'),
            'product': 'Spanish Latte',
            'quantity': 15,
            'unit_price': 75.0,
            'total': 1125.0,
            'customer': 'Walk-in',
        },
        {
            'id': 2,
            'date': (today - timedelta(days=0)).strftime('%Y-%m-%d'),
            'product': 'Brownies',
            'quantity': 8,
            'unit_price': 60.0,
            'total': 480.0,
            'customer': 'Walk-in',
        },
        {
            'id': 3,
            'date': (today - timedelta(days=1)).strftime('%Y-%m-%d'),
            'product': 'Cappuccino',
            'quantity': 12,
            'unit_price': 70.0,
            'total': 840.0,
            'customer': 'Walk-in',
        },
        {
            'id': 4,
            'date': (today - timedelta(days=1)).strftime('%Y-%m-%d'),
            'product': 'Matcha Latte',
            'quantity': 10,
            'unit_price': 80.0,
            'total': 800.0,
            'customer': 'Walk-in',
        },
        {
            'id': 5,
            'date': (today - timedelta(days=2)).strftime('%Y-%m-%d'),
            'product': 'Espresso',
            'quantity': 20,
            'unit_price': 65.0,
            'total': 1300.0,
            'customer': 'Walk-in',
        },
    ]
    
    context = {
        'sales': sales_data,
        'total_sales': sum(sale['total'] for sale in sales_data),
        'total_transactions': len(sales_data),
    }
    return render(request, 'dashboard/sales.html', context)

@login_required
def accounts_view(request):
    # Sample user accounts (hardcoded for now, will connect to database later)
    users = [
        {
            'id': 1,
            'first_name': 'John',
            'last_name': 'Staff1',
            'email': 'staff1@coffee.com',
            'role': 'Cashier',
            'initials': 'JS',
            'date_joined': '2024-01-15',
            'is_active': True
        },
        {
            'id': 2,
            'first_name': 'Jane',
            'last_name': 'Staff2',
            'email': 'staff2@coffee.com',
            'role': 'Cashier',
            'initials': 'JS',
            'date_joined': '2024-02-20',
            'is_active': True
        },
        {
            'id': 3,
            'first_name': 'Mike',
            'last_name': 'Staff3',
            'email': 'staff3@coffee.com',
            'role': 'Manager',
            'initials': 'MS',
            'date_joined': '2024-01-10',
            'is_active': True
        },
        {
            'id': 4,
            'first_name': 'Sarah',
            'last_name': 'Admin',
            'email': 'admin@coffee.com',
            'role': 'Admin',
            'initials': 'SA',
            'date_joined': '2024-01-01',
            'is_active': True
        },
    ]
    
    context = {
        'users': users,
        'total_users': len(users)
    }
    return render(request, 'dashboard/accounts.html', context)

@login_required
def audit_trail_view(request):
    # Sample audit trail data (hardcoded for now)
    today = datetime.now()
    audit_logs = [
        {
            'id': 1,
            'user': 'John Staff1',
            'action': 'Sale Transaction',
            'description': 'Completed sale of Spanish Latte (3x) - ₱225.00',
            'timestamp': (today - timedelta(hours=2)).strftime('%Y-%m-%d %H:%M:%S'),
            'ip_address': '192.168.1.101',
            'status': 'Success'
        },
        {
            'id': 2,
            'user': 'Jane Staff2',
            'action': 'Inventory Update',
            'description': 'Updated stock for Brownies from 15 to 20 units',
            'timestamp': (today - timedelta(hours=3)).strftime('%Y-%m-%d %H:%M:%S'),
            'ip_address': '192.168.1.102',
            'status': 'Success'
        },
        {
            'id': 3,
            'user': 'Mike Staff3',
            'action': 'Login',
            'description': 'User logged in successfully',
            'timestamp': (today - timedelta(hours=4)).strftime('%Y-%m-%d %H:%M:%S'),
            'ip_address': '192.168.1.103',
            'status': 'Success'
        },
        {
            'id': 4,
            'user': 'John Staff1',
            'action': 'Sale Transaction',
            'description': 'Completed sale of Cappuccino (2x) - ₱140.00',
            'timestamp': (today - timedelta(hours=5)).strftime('%Y-%m-%d %H:%M:%S'),
            'ip_address': '192.168.1.101',
            'status': 'Success'
        },
        {
            'id': 5,
            'user': 'Sarah Admin',
            'action': 'User Management',
            'description': 'Created new user account for Jane Staff2',
            'timestamp': (today - timedelta(days=1)).strftime('%Y-%m-%d %H:%M:%S'),
            'ip_address': '192.168.1.100',
            'status': 'Success'
        },
        {
            'id': 6,
            'user': 'Mike Staff3',
            'action': 'Failed Login',
            'description': 'Failed login attempt - incorrect password',
            'timestamp': (today - timedelta(days=1, hours=2)).strftime('%Y-%m-%d %H:%M:%S'),
            'ip_address': '192.168.1.103',
            'status': 'Failed'
        },
        {
            'id': 7,
            'user': 'John Staff1',
            'action': 'Price Update',
            'description': 'Updated price for Matcha Latte from ₱75.00 to ₱80.00',
            'timestamp': (today - timedelta(days=2)).strftime('%Y-%m-%d %H:%M:%S'),
            'ip_address': '192.168.1.101',
            'status': 'Success'
        },
        {
            'id': 8,
            'user': 'Sarah Admin',
            'action': 'System Settings',
            'description': 'Updated system timezone to Asia/Manila',
            'timestamp': (today - timedelta(days=3)).strftime('%Y-%m-%d %H:%M:%S'),
            'ip_address': '192.168.1.100',
            'status': 'Success'
        },
    ]
    
    context = {
        'audit_logs': audit_logs,
        'total_logs': len(audit_logs)
    }
    return render(request, 'dashboard/audit_trail.html', context)