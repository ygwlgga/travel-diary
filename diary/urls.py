from django.urls import path

from . import views

app_name = 'diary'

urlpatterns = [
    path('', views.TripListView.as_view(), name='trip_list'),
    path('trip/<int:pk>/', views.TripDetailView.as_view(), name='trip_detail'),
    path('map/', views.MapView.as_view(), name='map'),
    path('reviews/', views.reviews, name='reviews'),
]
