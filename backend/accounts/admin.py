from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User

@admin.register(User)
class CustomUserAdmin(UserAdmin):

    #Information displayed in the user list
    list_display = (
        'username',
        'email',
        'first_name',
        'last_name',
        'role',
        'is_staff',
        'is_active',
    )

    #Sidebar filters in the user list
    list_filter = (
        "role",
        "is_staff",
        "is_active",
    )

    #Fields Django Admin uses when displaying a user
    fieldsets = UserAdmin.fieldsets + (
        ("Veritime Organisation Role", {
            "fields": ("role",),
        }),
    )

    #Fields displayed when creating a new user
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Veritime Organisation Role", {
            "fields": ("role",),
        }),
        )

    #Allow administrators to search for users
    search_fields = (
        "username",
        "email",
        "first_name",
        "last_name",
    )

    ordering = ("username",)