from django.shortcuts import render

from .models import Chipta,Kino,Application
from .forms import ApplicationForm

def kino_view(request):
    kinolar = Kino.objects.all()
    return render(request,'kino.html',{'kinolar':kinolar})

def chipta_view(request):
    chiptalar = Chipta.objects.all()
    return render(request,'chipta.html',{'chiptalar':chiptalar})


def detail_view(request,pk):
    kino =  Kino.objects.get(pk=pk)
    return render(request,'detail.html/',{'kino':kino})

def home_view(request):
    kinolar = Kino.objects.all()
    return render(request,'home.html',{'kinolar':kinolar})
    
    
def application_form_view(request):
    form = ApplicationForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        form = ApplicationForm()
    return render(request,'application_form.html',{'form':form})    

def applicationss_view(request):
    applications = Application.objects.all().order_by('-time')
    return render(request,'applications_list.html',{'applications':applications})