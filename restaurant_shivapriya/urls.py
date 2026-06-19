from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # 1. Links your main pages (Home, Menu, About, Contact)
    path('', include('menu.urls')), 
    
    # 2. Links your reservation pages (Booking, Dashboard, Signup)
    path('bookings/', include('booking.urls')), 
    
    # 3. Links default Django login/logout views if you use them
    path('', include('django.contrib.auth.urls')), 
]
