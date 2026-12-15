from django.db import models

class Service(models.Model):
    title = models.CharField(max_length=120)
    summary = models.CharField(max_length=300)
    description = models.TextField()
    order = models.PositiveSmallIntegerField(default=0)
    # میخوایم ی بخش رو برداریم اما حذفش نکنیم پس از اکتیو استفاده میکنیم
    is_active = models.BooleanField(default=True)
    def __str__(self):
        return self.title