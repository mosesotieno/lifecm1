from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from django.db.models import Q

from .models import Sermon, Speaker, Series


def sermon_list(request):
    qs = Sermon.objects.select_related("speaker", "series")
    q = request.GET.get("q")
    if q:
        qs = qs.filter(Q(title__icontains=q) | Q(scripture__icontains=q) | Q(summary__icontains=q))
    speaker_id = request.GET.get("speaker")
    if speaker_id:
        qs = qs.filter(speaker_id=speaker_id)
    series_slug = request.GET.get("series")
    if series_slug:
        qs = qs.filter(series__slug=series_slug)

    paginator = Paginator(qs, 9)
    page = paginator.get_page(request.GET.get("page"))

    return render(request, "sermons/list.html", {
        "page_obj": page,
        "sermons": page.object_list,
        "speakers": Speaker.objects.all(),
        "series_list": Series.objects.all(),
        "q": q or "",
    })


def sermon_detail(request, slug):
    sermon = get_object_or_404(Sermon.objects.select_related("speaker", "series"), slug=slug)
    related = Sermon.objects.exclude(pk=sermon.pk)[:3]
    return render(request, "sermons/detail.html", {
        "sermon": sermon,
        "related": related,
    })


def series_detail(request, slug):
    series = get_object_or_404(Series, slug=slug)
    return render(request, "sermons/series_detail.html", {
        "series": series,
        "sermons": series.sermons.select_related("speaker"),
    })


def speaker_detail(request, pk):
    speaker = get_object_or_404(Speaker, pk=pk)
    return render(request, "sermons/speaker_detail.html", {
        "speaker": speaker,
        "sermons": speaker.sermons.all(),
    })