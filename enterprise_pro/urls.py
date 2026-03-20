# enterprise_pro/urls.py
from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView # Add this import

urlpatterns = [
    path('admin/', admin.site.urls),
    path('hr/', include('hr_vault.urls')),
    path('accounts/', include('django.contrib.auth.urls')),
    
    # This line fixes the 404 by sending the empty path to /hr/
    path('', RedirectView.as_view(url='/hr/', permanent=True)),
]