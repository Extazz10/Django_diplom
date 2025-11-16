from django.contrib import messages
from django.shortcuts import render, redirect
from menu.models import Product, Category, Review
def index(request):
    # Для главной показываю несколько популярных товаров
    products = Product.objects.filter(available=True).order_by('-created')
    coffee_products = products.filter(category__slug='kofe')
    cold_products = products.filter(category__slug='xolodnie-napitki')
    main_course = products.filter(category__slug='glavnie-blyuda')
    bakery_products = products.filter(category__slug='vyipechka')
    specials = products.filter(discount_percent__gt=0).order_by('-created')
    categories = Category.objects.all()
    reviews = Review.objects.select_related('user', 'product').order_by('-created')
    context = {
        'products': products,
        'categories': categories,
        'coffee_products': coffee_products,
        'reviews': reviews,
        'cold_products': cold_products,
        'main_course': main_course,
        'bakery_products': bakery_products,
        'specials': specials
    }
    return render(request, 'core/index.html', context)

def reservation(request):
    return redirect('menu:reservation_create')

def contact_view(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')
        messages.success(request, f"Спасибо, {name}! Мы получили ваше сообщение.")
        return redirect('core:index')
    return render(request, 'core/contact.html')

