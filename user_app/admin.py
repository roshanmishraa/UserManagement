# from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import User

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ['id', 'username', 'email', 'first_name', 'last_name', 'date_joined']
    search_fields = ['username', 'email', 'first_name', 'last_name']
    list_filter = ['date_joined']
    readonly_fields = ['date_joined']
    ordering = ['-date_joined']


### Save karo aur page refresh karo!



