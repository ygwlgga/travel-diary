from datetime import date

from django.test import Client, TestCase
from django.urls import reverse

from .models import Country, Photo, Trip


class TripModelTests(TestCase):
    def setUp(self):
        self.country = Country.objects.create(name='Япония')
        self.trip = Trip.objects.create(
            title='Токио',
            country=self.country,
            start_date=date(2024, 3, 10),
            end_date=date(2024, 3, 17),
            story='История поездки',
        )

    def test_str(self):
        self.assertEqual(str(self.trip), 'Токио')

    def test_duration(self):
        self.assertEqual(self.trip.duration_days, 8)

    def test_get_absolute_url(self):
        self.assertEqual(self.trip.get_absolute_url(), f'/trip/{self.trip.pk}/')


class ViewsTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.country = Country.objects.create(name='Италия')
        self.trip = Trip.objects.create(
            title='Рим',
            country=self.country,
            start_date=date(2022, 9, 12),
            end_date=date(2022, 9, 16),
            story='Колизей и паста',
        )

    def test_list_page(self):
        r = self.client.get(reverse('diary:trip_list'))
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, 'Рим')
        self.assertContains(r, 'Италия')

    def test_detail_page(self):
        r = self.client.get(reverse('diary:trip_detail', args=[self.trip.pk]))
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, 'Колизей и паста')

    def test_map_page(self):
        r = self.client.get(reverse('diary:map'))
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, 'Здесь когда-нибудь будет карта')

    def test_search(self):
        r = self.client.get(reverse('diary:trip_list'), {'q': 'Рим'})
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, 'Рим')
