from django.contrib import admin
from .models import Cinema, Janr, Davlat, Rejissor, KinoTuri


@admin.register(Janr)
class JanrAdmin(admin.ModelAdmin):
    list_display = ('id', 'nomi')
    search_fields = ('nomi',)


@admin.register(Davlat)
class DavlatAdmin(admin.ModelAdmin):
    list_display = ('id', 'nomi')
    search_fields = ('nomi',)


@admin.register(Rejissor)
class RejissorAdmin(admin.ModelAdmin):
    list_display = ('id', 'ism_familiya')
    search_fields = ('ism_familiya',)


@admin.register(KinoTuri)
class KinoTuriAdmin(admin.ModelAdmin):
    list_display = ('id', 'nomi')


@admin.register(Cinema)
class CinemaAdmin(admin.ModelAdmin):
    list_display = ('id', 'nomi', 'chiqarilgan_yil', 'davlat', 'rejissor', 'reyting', 'yaratilgan')
    list_filter = ('janr', 'kino_turi', 'davlat', 'chiqarilgan_yil')
    search_fields = ('nomi', 'tavsif')
    filter_horizontal = ('janr', 'kino_turi')

