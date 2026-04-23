from django.db import models
from django.contrib.auth.models import AbstractUser

class Admin(AbstractUser):
    yosh = models.PositiveIntegerField(null=True, blank=True)
    ish_vaqti = models.CharField(max_length=100)

    def __str__(self):
        return self.username

class Suv(models.Model):
    brend = models.CharField(max_length=100)
    narx = models.DecimalField(max_digits=10, decimal_places=2)
    litr = models.DecimalField(max_digits=5, decimal_places=2)
    batafsil = models.TextField()

    def __str__(self):
        return f"{self.brend} ({self.litr}L)"

class Mijoz(models.Model):
    ism = models.CharField(max_length=100)
    tel = models.CharField(max_length=20)
    manzil = models.CharField(max_length=255)
    qarz = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    def __str__(self):
        return self.ism

class Haydovchi(models.Model):
    ism = models.CharField(max_length=100)
    tel = models.CharField(max_length=20)
    smena = models.CharField(max_length=50)

    def __str__(self):
        return self.ism

class Buyurtma(models.Model):
    suv = models.ForeignKey(Suv, on_delete=models.CASCADE)
    sana = models.DateTimeField(auto_now_add=True)
    mijoz = models.ForeignKey(Mijoz, on_delete=models.CASCADE)
    miqdor = models.PositiveIntegerField()
    umumiy_narx = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)
    admin = models.ForeignKey(Admin, on_delete=models.SET_NULL, null=True)
    haydovchi = models.ForeignKey(Haydovchi, on_delete=models.SET_NULL, null=True)

    def save(self, *args, **kwargs):
        # Umumiy narxni avtomat hisoblash
        self.umumiy_narx = self.suv.narx * self.miqdor
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Buyurtma: {self.mijoz.ism} - {self.suv.brend}"