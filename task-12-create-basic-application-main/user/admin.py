from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User
from django.utils.translation import gettext_lazy as _


class CustomUserAdmin(UserAdmin):
    list_display = ("username", "email", "full_name", "is_verified", "is_staff")
    search_fields = ("username", "email", "full_name")
    list_filter = ("is_verified", "is_staff", "is_active")

    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        (_('Personal info'), {'fields': ('first_name', 'last_name', 'email', 'full_name')}),
        (_('Profile info'), {'fields': ('bio', 'avatar', 'is_verified', 'verification_token')}),
        (_('Permissions'), {
            'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions'),
        }),
        (_('Import dates'), {'fields': ('last_login', 'date_joined')}),
    )

admin.site.register(User, CustomUserAdmin)