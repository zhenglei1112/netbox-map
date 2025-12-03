from django.urls import path
from . import views

urlpatterns = [
    path('sites/<int:pk>/map/', views.SiteMapView.as_view(), name='site_map'),
]
