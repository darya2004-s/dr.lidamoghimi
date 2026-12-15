from django.contrib import admin
from .models import Service

class ServiceAdmin(admin.ModelAdmin):
    list_display = ("title", "order", "is_active")
    
    
admin.site.register(Service , ServiceAdmin)
