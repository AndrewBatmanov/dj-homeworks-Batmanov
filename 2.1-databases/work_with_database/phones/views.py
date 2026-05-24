from django.shortcuts import render, redirect, get_object_or_404
from .models import Phone


def index(request):
    return redirect('catalog')


def show_catalog(request):
    sort = request.GET.get('sort', 'name')   # по умолчанию 'name'

    sort_mapping = {
        'name': 'name',
        'min_price': 'price',
        'max_price': '-price',
    }

    order_field = sort_mapping.get(sort, 'name')

    phones = Phone.objects.all().order_by(order_field)

    template = 'catalog.html'
    context = {
        'phones': phones,
        'current_sort': sort,
    }
    return render(request, template, context)


def show_product(request, slug):
    phone = get_object_or_404(Phone, slug=slug)
    template = 'product.html'
    context = {'phone': phone}
    return render(request, template, context)