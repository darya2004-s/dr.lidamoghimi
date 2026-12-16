from django.db import models
from django.conf import settings

class Service(models.Model):
    title = models.CharField(max_length=120)
    summary = models.CharField(max_length=300)
    description = models.TextField()
    order = models.PositiveSmallIntegerField(default=0)
    # میخوایم ی بخش رو برداریم اما حذفش نکنیم پس از اکتیو استفاده میکنیم
    is_active = models.BooleanField(default=True)
    def __str__(self):
        return self.title
    
class DoctorProfile(models.Model):
    full_name = models.CharField(max_length=150)
    specialty = models.CharField(max_length=150)
    bio = models.TextField()
    education = models.TextField(blank=True)
    experience_years = models.PositiveSmallIntegerField(default=0)
    phone = models.CharField(max_length=20)
    email = models.EmailField(blank=True)
    address = models.TextField(blank=True)
    working_hours = models.TextField(blank=True)

    def __str__(self):
        return self.full_name
class ContactMessage(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="contact_messages"
    )

    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    subject = models.CharField(max_length=200)
    message = models.TextField()

    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.subject
    

class BlogCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name

class BlogPost(models.Model):

    STATUS_CHOICES = (
        ("draft", "Draft"),
        ("published", "Published"),
    )

    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    summary = models.CharField(max_length=300)
    content = models.TextField()

    category = models.ForeignKey(
        BlogCategory,
        on_delete=models.PROTECT,
        related_name="posts"
    )

    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name="blog_posts"
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="draft"
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    published_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.title
