from django.db.models import Q
from django.shortcuts import render
from django.views.generic import DetailView, ListView, TemplateView

from .models import Country, Trip


class TripListView(ListView):
    """Главная страница: список поездок (название, даты, страна)."""
    model = Trip
    template_name = 'diary/trip_list.html'
    context_object_name = 'trips'
    paginate_by = 9

    def get_queryset(self):
        qs = Trip.objects.select_related('country').prefetch_related('photos')
        q = self.request.GET.get('q', '').strip()
        country = self.request.GET.get('country', '')
        if q:
            qs = qs.filter(
                Q(title__icontains=q)
                | Q(country__name__icontains=q)
                | Q(story__icontains=q)
            )
        if country.isdigit():
            qs = qs.filter(country_id=int(country))
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['countries'] = Country.objects.all()
        ctx['q'] = self.request.GET.get('q', '').strip()
        ctx['selected_country'] = self.request.GET.get('country', '')
        params = self.request.GET.copy()
        params.pop('page', None)
        ctx['query_string'] = params.urlencode()
        return ctx


class TripDetailView(DetailView):
    """Страница поездки: полный рассказ и фотографии."""
    model = Trip
    template_name = 'diary/trip_detail.html'
    context_object_name = 'trip'

    def get_queryset(self):
        return Trip.objects.select_related('country').prefetch_related('photos')


class MapView(TemplateView):
    """Статичная страница «Карта путешествий»."""
    template_name = 'diary/map.html'



def reviews(request):
    return render(request, 'diary/reviews.html', {})

