from django.http import HttpRequest
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from .models import Category, Car
from .forms import CategoryForm, CarForm
from .decorators import permission_required

def home(request:HttpRequest):
    categories = Category.objects.all()
    cars = Car.objects.all()
    
    context= {
        "categories": categories,
        "cars": cars,
    }

    return render(request, "app/index.html", context)


def car_detail(request, pk):
    car = Car.objects.get(pk=pk)

    context = {
        "car": car
    }

    return render(request, "app/cars_detail.html", context)


def category_detail(request, pk):
    category = Category.objects.get(pk=pk)

    context = {
        "category": category
    }

    return render(request, "app/category_detail.html", context)

@login_required
def create_car(request: HttpRequest):
    if request.method == 'POST':
        form = CarForm(data=request.POST, files=request.FILES)
        if form.is_valid():

            car = form.save(commit=False)
            car.owner = request.user
            form.save()

            return redirect('detail', pk=car.pk)
    else:
        form = CarForm()

    context = {
        "form": form,
    }
    return render(request, 'app/create_car.html', context)

@login_required
def create_category(request: HttpRequest):
    if request.method == 'POST':
        form = CategoryForm(data=request.POST, files=request.FILES)
        if form.is_valid():
            form.save()
    else:
        form = CategoryForm()

    context = {
        "form": form,
    }
    return render(request, 'app/create_category.html', context)

@permission_required()
def update_car(request: HttpRequest, pk):
    car = Car.objects.get(pk=pk)

    if request.method == 'POST':
        form = CarForm(request.POST, request.FILES, instance=car)
        if form.is_valid():
            car = form.save()
            return redirect("car_detail", pk=car.pk)
    else:
        form = CarForm(instance=car)

    context = {
        "form": form,
        "car": car
    }

    return render(request, "app/create_car.html", context)


def update_category(request: HttpRequest, pk):
    category = Category.objects.get(pk=pk)

    if request.method == 'POST':
        form = CategoryForm(request.POST, request.FILES, instance=category)
        if form.is_valid():
            category = form.save()
            return redirect("category_detail", pk=category.pk)

    else:
        form = CategoryForm(instance=category)

    context = {
        "form": form,
        "category": category
    }

    return render(request, "app/create_category.html", context)

@permission_required()
def delete_car(request: HttpRequest, pk):
    cars = Car.objects.get(pk=pk)

    if request.method == 'POST':
        cars.delete()
        return redirect("home")

    context = {
        "cars": cars
    }

    return render(request, "app/delete_car.html", context)


def delete_category(request: HttpRequest, pk):
    category = Category.objects.get(pk=pk)

    if request.method == 'POST':
        category.delete()
        return redirect("home")

    context = {
        "category": category
    }

    return render(request, "app/delete_category.html", context)


