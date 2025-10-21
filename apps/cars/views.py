from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from .models import Car
from .forms import CarFilterForm

def car_list(request):
    cars = Car.objects.all()
    form = CarFilterForm(request.GET or None)
    if form.is_valid():
        if form.cleaned_data.get('brand'):
            cars = cars.filter(brand=form.cleaned_data['brand'])
        if form.cleaned_data.get('min_price'):
            cars = cars.filter(price__gte=form.cleaned_data['min_price'])
        if form.cleaned_data.get('max_price'):
            cars = cars.filter(price__lte=form.cleaned_data['max_price'])
        if form.cleaned_data.get('search'):
            cars = cars.filter(model__icontains=form.cleaned_data['search'])

    sort = request.GET.get('sort')
    if sort == 'price_asc':
        cars = cars.order_by('price')
    elif sort == 'price_desc':
        cars = cars.order_by('-price')

    paginator = Paginator(cars, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'form': form,
        'page_obj': page_obj,
        'sort': sort,
    }
    return render(request, 'cars/car_list.html', context)

def car_detail(request, pk):
    car = get_object_or_404(Car, pk=pk)
    return render(request, 'cars/car_detail.html', {'car': car})
