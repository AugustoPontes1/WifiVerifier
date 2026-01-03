from django.urls import path
from . import views


urlpatterns = [
    path("", views.home, name="home"),
    path("resultados/", views.resultados, name="resultados"),
    path("conceitos/", views.conceitos, name="conceitos"),
    path("metodologia/", views.metodologia, name="metodologia"),
]
