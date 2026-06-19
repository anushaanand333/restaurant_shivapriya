from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, TableBooking

class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ['username', 'email', 'role', 'is_staff', 'is_superuser']
    fieldsets = UserAdmin.fieldsets + (
        ('Role Configuration Control', {'fields': ('role', 'phone')}),
    )

admin.site.register(CustomUser, CustomUserAdmin)
admin.site.register(TableBooking)
