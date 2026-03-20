# hr_vault/urls.py
from django.urls import path
from .views import EmployeeListView, EmployeeCreateView

urlpatterns = [
    # This makes 'http://127.0.0.1:8000/hr/' point to the list view
    path('', EmployeeListView.as_view(), name='employee_list'),
    
    # This makes 'http://127.0.0.1:8000/hr/add/' point to the form
    path('add/', EmployeeCreateView.as_view(), name='employee_add'),
]