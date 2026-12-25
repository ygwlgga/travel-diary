from django.db import models
from django.urls import reverse


class Country(models.Model):
    name = models.CharField('Название', max_length=100, unique=True)

    class Meta:
        verbose_name = 'Страна'
        verbose_name_plural = 'Страны'
        ordering = ['name']

    def __str__(self):
        return self.name


class Trip(models.Model):
    """Поездка / запись в дневнике путешественника."""
    title = models.CharField('Название поездки', max_length=200)
    country = models.ForeignKey(
        Country,
        on_delete=models.PROTECT,
        related_name='trips',
        verbose_name='Страна',
    )
    start_date = models.DateField('Дата начала')
    end_date = models.DateField('Дата окончания')
    story = models.TextField('Рассказ о путешествии')
    cover = models.ImageField('Обложка', upload_to='trips/covers/', blank=True)

    class Meta:
        verbose_name = 'Поездка'
        verbose_name_plural = 'Поездки'
        ordering = ['-start_date']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('diary:trip_detail', args=[self.pk])

    @property
    def duration_days(self):
        return (self.end_date - self.start_date).days + 1


class Photo(models.Model):
    """Фотография из путешествия."""
    trip = models.ForeignKey(
        Trip,
        on_delete=models.CASCADE,
        related_name='photos',
        verbose_name='Поездка',
    )
    image = models.ImageField('Фото', upload_to='trips/photos/')
    caption = models.CharField('Подпись', max_length=255, blank=True)
    order = models.PositiveIntegerField('Порядок', default=0)

    class Meta:
        verbose_name = 'Фотография'
        verbose_name_plural = 'Фотографии'
        ordering = ['order', 'id']

    def __str__(self):
        return self.caption or f'Фото #{self.pk}'
