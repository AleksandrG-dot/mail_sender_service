from django.contrib import admin

from users.models import User


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "email",
        "username",
        "country",
        "phone",
        "avatar",
        "password",
    )
    search_fields = ("email",)
