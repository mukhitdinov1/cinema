from django.urls import path
from .views import chipta_view,kino_view,detail_view,home_view,application_form_view

urlpatterns = [
    path('chipta/',chipta_view,name='chipta'),
    path('kino/',kino_view,name='kino'),
    path('home/',home_view,name='home'),
    path('detail/<int:pk>/',detail_view,name='detail'),
    path('application_form/',application_form_view,name='application_form')
    
]
