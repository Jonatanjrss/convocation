from django.urls import path

from dj_project.core import views

urlpatterns = [
    path('', views.index, name='index')
]
