# hr_vault/models.py
from django.db import models
from django.conf import settings
from django_cryptography.fields import encrypt

class EmployeeRecord(models.Model):
    employee_name = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    
    # Encrypted fields
    bank_account_number = encrypt(models.CharField(max_length=50))
    annual_salary = encrypt(models.DecimalField(max_digits=12, decimal_places=2))
    
    added_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.employee_name