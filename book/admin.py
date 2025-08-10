from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import Book, User, Order


# Register your models here.
admin.site.site_header = 'Book Admin'
admin.site.site_title = 'Order Admin'
admin.site.index_title = 'User Admin'