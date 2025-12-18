from django.db import models
from django.contrib.auth.models import User

class empolyee(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    eno = models.IntegerField()
    ename = models.CharField(max_length=100)
    esalary = models.IntegerField()
    eaddress = models.CharField(max_length=255)
    ephoto = models.ImageField(upload_to='images/', null=True, blank=True)

    def __str__(self):
        return self.ename


class Profile(models.Model):
    ROLE_CHOICES = (
        ('Manager', 'Manager'),
        ('Employee', 'Employee'),
    )
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)

    def __str__(self):
        return self.user.username
