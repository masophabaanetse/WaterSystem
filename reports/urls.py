from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('report/', views.report_leak, name='report'),
    path('track/', views.track, name='track'),
    path('dashboard/', views.dashboard, name='dashboard'),
]