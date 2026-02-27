from django.contrib import admin
from django.contrib.auth.models import User

from Admin.models import Student

# Register your models here.
admin.site.register(Student)
