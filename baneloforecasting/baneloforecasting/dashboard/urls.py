from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard_view, name='dashboard'),
    path('inventory/', views.inventory_view, name='inventory'),
    path('settings/', views.settings_view, name='settings'),
    path('sales/', views.sales_view, name='sales'),
    path('accounts/', views.accounts_view, name='accounts'),
    path('audit-trail/', views.audit_trail_view, name='audit_trail'),
]