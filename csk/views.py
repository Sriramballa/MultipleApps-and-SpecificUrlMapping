from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.


def msd(request):
    return render(request,'msd.html')

def raina(request):
    return render(request,'raina.html')

def jadeja(request):
    return HttpResponse('<h1> He is the Best Alrounder of Indian Cricket </h1>')