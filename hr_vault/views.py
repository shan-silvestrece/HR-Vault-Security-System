# hr_vault/views.py
from django.views.generic import ListView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .models import EmployeeRecord

class EmployeeListView(LoginRequiredMixin, ListView):
    model = EmployeeRecord
    template_name = 'hr_vault/employee_list.html'
    context_object_name = 'employees'

class EmployeeCreateView(LoginRequiredMixin, CreateView):
    model = EmployeeRecord
    template_name = 'hr_vault/employee_form.html'
    fields = ['employee_name', 'department', 'bank_account_number', 'annual_salary']
    success_url = reverse_lazy('employee_list')

    def form_valid(self, form):
        # Automatically set the 'added_by' field to the current user
        form.instance.added_by = self.request.user
        return super().form_valid(form)