from django.shortcuts import render

from .models import Chipta,Kino

def kino_view(request):
    kinolar = Kino.objects.all()
    return render(request,'kino.html',{'kinolar':kinolar})

def chipta_view(request):
    chiptalar = Chipta.objects.all()
    return render(request,'chipta.html',{'chiptalar':chiptalar})


