from django.db import models

# Create your models here.

class University(models.Model):
    uid = models.IntegerField(primary_key=True)
    uname = models.CharField(max_length=200)
    foundation_year = models.DateField()
    email = models.EmailField(unique=True)
    city = models.CharField(max_length=100)
    mobile_no = models.CharField(max_length=15, default="0000000000")
    state = models.CharField(max_length=200)
    website = models.CharField(max_length=100)
    address = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'university_info'