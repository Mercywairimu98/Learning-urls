from django.urls import path
from . import views

urlpatterns = [
    path('', views.app_four_view, name='app_four')
]