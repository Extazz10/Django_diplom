from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Product, Category, Favourite
from .forms import ProductSearchForm, ReviewForm, ReservationForm

def product_list(request):
    form = ProductSearchForm(request.GET or None)
    q = request.GET.get('q', '').strip()
    cat_slug = request.GET.get('category', '')
    products = Product.objects.filter(available=True)

    if q:
        products = products.filter(name__icontains=q)
    if cat_slug:
        products = products.filter(category__slug=cat_slug)

    categories = Category.objects.all()


    user_fav_pks = set()
    if request.user.is_authenticated:
        user_fav_pks = set(Favourite.objects.filter(user=request.user).values_list('product_id', flat=True))

    context = {
        'products': products,
        'categories': categories,
        'q': q,
        'cat_slug': cat_slug,
        'form': form,
        'user_fav_pks': user_fav_pks,
    }
    return render(request, 'menu/product_list.html', context)


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, available=True)
    reviews = product.reviews.select_related('user').order_by('-created')
    review_form = ReviewForm()
    is_favourite = False
    if request.user.is_authenticated:
        is_favourite = Favourite.objects.filter(user=request.user, product=product).exists()

    if request.method == 'POST':
        if not request.user.is_authenticated:
            messages.error(request, 'Нужно войти, чтобы оставить отзыв')
            return redirect('users:login')
        review_form = ReviewForm(request.POST)
        if review_form.is_valid():
            rev = review_form.save(commit=False)
            rev.product = product
            rev.user = request.user
            rev.save()
            messages.success(request, "Спасибо за отзыв!")
            return redirect('menu:product_detail', slug=product.slug)
    context = {
        'product': product,
        'reviews': reviews,
        'review_form': review_form,
        'is_favourite': is_favourite
    }
    return render(request, 'menu/product_detail.html', context)


@login_required
def toggle_favourite(request, pk):
    product = get_object_or_404(Product, pk=pk)
    fav, created = Favourite.objects.get_or_create(user=request.user, product=product)
    if not created:
        fav.delete()
        messages.info(request, "Убрано из избранного")
    else:
        messages.success(request, "Добавлено в избранное")
    return redirect(request.META.get('HTTP_REFERER', '/menu/'))


@login_required
def favourites_list(request):
    favs = Favourite.objects.filter(user=request.user).select_related('product')
    return render(request, 'menu/favourites.html', {'favs': favs})


@login_required
def reservation_create(request):
    if request.method == 'POST':
        form = ReservationForm(request.POST)
        if form.is_valid():
            reserv = form.save(commit=False)
            reserv.user = request.user
            reserv.save()
            messages.success(request, "Бронирование принято.")
            return redirect('menu:product_list')
        else:
            messages.error(request, "Пожалуйста, исправьте ошибки в форме.")
    else:
        form = ReservationForm(initial={
            'name': request.user.get_full_name() or request.user.username
        })
    return render(request, 'menu/reservation_create.html', {'form': form})




