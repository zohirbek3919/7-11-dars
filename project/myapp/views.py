from django.shortcuts import render, get_object_or_404
from .models import Cinema, Janr, KinoTuri, Davlat


def kino_list(request):
    kinolar = Cinema.objects.select_related('davlat', 'rejissor').prefetch_related('janr', 'kino_turi')

    selected_janr = request.GET.get('janr', '')
    selected_tur = request.GET.get('tur', '')
    selected_davlat = request.GET.get('davlat', '')
    selected_yil = request.GET.get('yil', '')

    if selected_janr:
        kinolar = kinolar.filter(janr__id=selected_janr)
    if selected_tur:
        kinolar = kinolar.filter(kino_turi__nomi=selected_tur)
    if selected_davlat:
        kinolar = kinolar.filter(davlat__id=selected_davlat)
    if selected_yil:
        kinolar = kinolar.filter(chiqarilgan_yil=selected_yil)

    context = {
        'kinolar': kinolar,
        'janrlar': Janr.objects.all(),
        'turlar': KinoTuri.objects.all(),
        'davlatlar': Davlat.objects.all(),
        'selected_janr': selected_janr,
        'selected_tur': selected_tur,
        'selected_davlat': selected_davlat,
        'selected_yil': selected_yil,
    }
    return render(request, 'myapp/kino_list.html', context)


def kino_detail(request, pk):
    kino = get_object_or_404(Cinema, pk=pk)

    janr_ids = kino.janr.values_list('id', flat=True)
    oxshash_kinolar = Cinema.objects.filter(janr__id__in=janr_ids).exclude(pk=pk).distinct()[:5]

    context = {
        'kino': kino,
        'oxshash_kinolar': oxshash_kinolar,
    }
    return render(request, 'myapp/kino_detail.html', context)
