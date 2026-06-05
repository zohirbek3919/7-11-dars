from django.db import models
from django.core.validators import FileExtensionValidator
from django.contrib.auth.models import User


class Janr(models.Model):
    nomi = models.CharField(max_length=100, verbose_name="Janr nomi")

    class Meta:
        verbose_name = "Janr"
        verbose_name_plural = "Janrlar"

    def __str__(self):
        return self.nomi


class Davlat(models.Model):
    nomi = models.CharField(max_length=100, verbose_name="Davlat nomi")

    class Meta:
        verbose_name = "Davlat"
        verbose_name_plural = "Davlatlar"

    def __str__(self):
        return self.nomi


class Rejissor(models.Model):
    ism_familiya = models.CharField(max_length=200, verbose_name="Ism familya")
    rasm = models.ImageField(upload_to='rejissorlar/', null=True, blank=True, verbose_name="Rasmi")
    bio = models.TextField(null=True, blank=True, verbose_name="Biografiya")

    class Meta:
        verbose_name = "Rejissor"
        verbose_name_plural = "Rejissorlar"

    def __str__(self):
        return self.ism_familiya


class KinoTuri(models.Model):
    TURLAR = [
        ('yoshlar', 'Yoshlar uchun'),
        ('kattalar', 'Kattalar uchun'),
        ('serial', 'Serial'),
        ('premyera', 'Premyera'),
    ]
    nomi = models.CharField(max_length=50, choices=TURLAR, unique=True, verbose_name="Tur nomi")

    class Meta:
        verbose_name = "Kino turi"
        verbose_name_plural = "Kino turlari"

    def __str__(self):
        return self.get_nomi_display()


class Cinema(models.Model):
    nomi = models.CharField(max_length=255, verbose_name="Nomi")
    poster = models.ImageField(upload_to='movie/images/', null=True, blank=True, verbose_name="Poster")
    video = models.FileField(
        upload_to='movie/cinemas/',
        null=True,
        blank=True,
        validators=[FileExtensionValidator(
            ['mp4', 'mov', 'avi'],
            message="Faqat mp4, mov, avi formatlariga ruxsat berilgan!"
        )],
        verbose_name="Video"
    )
    tavsif = models.TextField(null=True, blank=True, verbose_name="Tavsif")
    yaratilgan = models.DateTimeField(auto_now_add=True, verbose_name="Qo'shilgan sana")
    chiqarilgan_yil = models.PositiveSmallIntegerField(null=True, blank=True, verbose_name="Chiqarilgan yil")
    reyting = models.DecimalField(max_digits=3, decimal_places=1, default=0.0, verbose_name="Reyting")

    janr = models.ManyToManyField(Janr, verbose_name="Janrlar", blank=True)
    davlat = models.ForeignKey(Davlat, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Davlat")
    rejissor = models.ForeignKey(Rejissor, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Rejissor")
    kino_turi = models.ManyToManyField(KinoTuri, verbose_name="Kino turlari", blank=True)

    class Meta:
        verbose_name = "Kino"
        verbose_name_plural = "Kinolar"
        ordering = ['-yaratilgan']

    def __str__(self):
        return self.nomi
        


        

    
    



