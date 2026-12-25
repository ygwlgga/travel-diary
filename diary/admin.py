from django.contrib import admin

from .models import Country, Photo, Trip


class PhotoInline(admin.TabularInline):
    model = Photo
    extra = 1
    fields = ('image', 'caption', 'order')


@admin.register(Country)
class CountryAdmin(admin.ModelAdmin):
    search_fields = ['name']


@admin.register(Trip)
class TripAdmin(admin.ModelAdmin):
    list_display = ['title', 'country', 'start_date', 'end_date']
    list_filter = ['country', 'start_date']
    search_fields = ['title', 'story']
    date_hierarchy = 'start_date'
    inlines = [PhotoInline]


@admin.register(Photo)
class PhotoAdmin(admin.ModelAdmin):
    list_display = ['__str__', 'trip', 'order']
    list_filter = ['trip']
