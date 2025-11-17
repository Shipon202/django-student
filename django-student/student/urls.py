from django.urls import path
from . import views
urlpatterns = [
    path('profile', views.profile, name='student-profile'),
    path('home', views.home, name='student-home'),
]