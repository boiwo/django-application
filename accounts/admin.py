# accounts/admin.py
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

class CustomUserAdmin(UserAdmin):
    # Fields to display in the admin user list
    list_display = ("email", "username", "is_staff", "is_active", "email_verified")
    list_filter = ("is_staff", "is_active", "email_verified")

    # Fields available when editing a user in admin
    fieldsets = (
        (None, {"fields": ("username", "email", "password")}),
        ("Permissions", {"fields": ("is_staff", "is_active", "is_superuser", "groups", "user_permissions")}),
        ("Important dates", {"fields": ("last_login", "date_joined")}),
        ("Verification", {"fields": ("email_verified",)}),
    )

    # Fields shown when creating a new user in admin
    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": ("username", "email", "password1", "password2", "is_staff", "is_active"),
        }),
    )

    search_fields = ("email", "username")
    ordering = ("email",)

# Register the custom user model with custom admin
admin.site.register(User, CustomUserAdmin)
