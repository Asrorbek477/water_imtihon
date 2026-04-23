from django.db import models
from django.contrib.auth.models import AbstractUser

class Admin(AbstractUser):
    yosh = models.IntegerField(null=True, blank=True)
    ish_vaqti = models.CharField(max_length=100)

class Mijoz(models.Model):
    ism = models.CharField(max_length=100)
    tel = models.CharField(max_length=20)
    manzil = models.CharField(max_length=255)
    qarz = models.DecimalField(max_digits=10, decimal_places=2, default=0)

class Haydovchi(models.Model):
    ism = models.CharField(max_length=100)
    tel = models.CharField(max_length=20)
    smena = models.CharField(max_length=50)

class Suv(models.Model):
    brend = models.CharField(max_length=100)
    narx = models.DecimalField(max_digits=10, decimal_places=2)
    litr = models.FloatField()
    batafsil = models.TextField()

class Buyurtma(models.Model):
    suv = models.ForeignKey(Suv, on_delete=models.CASCADE)
    mijoz = models.ForeignKey(Mijoz, on_delete=models.CASCADE)
    sana = models.DateTimeField(auto_now_add=True)
    miqdor = models.IntegerField()
    umumiy_narx = models.DecimalField(max_digits=12, decimal_places=2)
    admin = models.ForeignKey(Admin, on_delete=models.SET_NULL, null=True)
    haydovchi = models.ForeignKey(Haydovchi, on_delete=models.SET_NULL, null=True)