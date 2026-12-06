from django.urls import path
from .views import chipta_view,kino_view

urlpatterns = [
    path('chipta/',chipta_view,name='chipta'),
    path('kino/',kino_view,name='kino')
]
