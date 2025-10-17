from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, Address

# Register your models here.

class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ('username', 'email', 'phone', 'is_staff', 'is_active')
    fieldsets =UserAdmin.fieldsets + (
        (None, {
            "fields": (
                'phone', 'avatar'
            ),
        }),
    )
    

admin.site.register(CustomUser, CustomUserAdmin)

admin.site.register(Address)
