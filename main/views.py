from django.shortcuts import render


from django.shortcuts import render
from .models import Darslik

def darsliklar_sahifasi(request):
    darsliklar = Darslik.objects.all()
    return render(request, 'darsliklar.html', {'darsliklar': darsliklar})