from django.contrib import admin
from .models import Service,DoctorProfile,ContactMessage,BlogCategory,BlogPost


   # تو پنل ادمین بیار جدول پروفایل دکتر رو 
@admin.register(DoctorProfile)
class DoctorProfileAdmin(admin.ModelAdmin):
    list_display = ("full_name", "specialty", "phone")


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("title", "order", "is_active")
    # فیلتر فعال بودن یا نه
    list_filter = ("is_active",)
    # اجازه سرچ
    search_fields = ("title",)
    


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("subject", "name", "email", "is_read", "created_at")
    list_filter = ("is_read", "created_at")
    search_fields = ("name", "email", "subject")
    # فقط قابل خوندن عه برای تغییر دادن اجازه ای نداریم
    readonly_fields = ("created_at",)


@admin.register(BlogCategory)
class BlogCategoryAdmin(admin.ModelAdmin):
    # Slug یک شناسه متنی برای استفاده در آدرس صفحه است که معمولاً از عنوان مقاله
    list_display = ("name", "slug")
    search_fields = ("name",)


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "author", "status", "created_at")
    list_filter = ("status", "category", "created_at")
    search_fields = ("title", "summary", "content")
    #  فیلد های slug به صورت خودکار پر میشوند
    prepopulated_fields = {"slug": ("title",)}