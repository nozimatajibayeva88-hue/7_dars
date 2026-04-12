from django.shortcuts import render
from django.http import HttpRequest, HttpResponse

from .models import Car, Brand

def home(request: HttpRequest):
    car = Car.objects.all()
    brand = Brand.objects.all()

    context = {
        'car': car,
        'brands': brand
    }

    return render(request, 'main/index.html')

def car_by_brands(request, brand_id):
    brand = Brand.objects.all()
    car = Car.objects.filter(brand_id=brand_id)

    context = {
        'car': car,
        'brands': brand
    }


    return render(request, 'main/index.html')

def car_detail(request, car_id: int):
    brand = Brand.objects.all()
    car = Car.objects.filter(id=car_id)
    context = {
        'car': car,
        'brands': brand
    }

    return render(request, 'main/detail.html')

def about(request):
    return render(request, 'main/about/html')

def add_book(request: HttpRequest):
    print(request.GET)
    return HttpResponse("salom")