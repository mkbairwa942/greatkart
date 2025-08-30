from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, ReviewRating, ProductGallery
from category.models import Category
from carts.models import CartItem
from django.db.models import Q

from carts.views import _cart_id
from django.core.paginator import EmptyPage, PageNotAnInteger, Paginator
from django.http import HttpResponse
from .forms import ReviewForm
from django.contrib import messages
from orders.models import OrderProduct
from category.models import Category, SubCategory, SubSubCategory


from django.core.paginator import Paginator
from django.shortcuts import render, get_object_or_404
from store.models import Product, ReviewRating, Category


from django.core.paginator import Paginator
from django.shortcuts import render
from .models import Product

def store(request):
    # Get search query
    query = request.GET.get('q')
    if query:
        products = Product.objects.filter(product_name__icontains=query, is_available=True).order_by('-created_date')
    else:
        products = Product.objects.filter(is_available=True).order_by('-created_date')

    # Apply pagination (12 per page, you can change number)
    paginator = Paginator(products, 12)
    page = request.GET.get('page')
    paged_products = paginator.get_page(page)

    context = {
        'products': paged_products,
    }
    return render(request, 'store/store.html', context)



# def products_by_category(request, category_slug):
#     category = get_object_or_404(Category, slug=category_slug)
#     subcats = SubCategory.objects.filter(category=category)
#     subsubcats = SubSubCategory.objects.filter(subcategory__in=subcats)
#     products = Product.objects.filter(subsubcategory__in=subsubcats)
#     return render(request, 'store/store.html', {'products': products, 'category': category})

# def products_by_subcategory(request, subcategory_slug):
#     subcategory = get_object_or_404(SubCategory, slug=subcategory_slug)
#     products = Product.objects.filter(subcategory=subcategory)
#     return render(request, 'store/store.html', {'products': products, 'subcategory': subcategory})

# def products_by_subsubcategory(request, subsubcategory_slug):
#     subsubcategory = get_object_or_404(SubSubCategory, slug=subsubcategory_slug)
#     products = Product.objects.filter(subsubcategory=subsubcategory)
#     return render(request, 'store/store.html', {'products': products, 'subsubcategory': subsubcategory})

def products_by_category(request, category_slug):
    products = Product.objects.filter(
        subsubcategory__subcategory__category__slug=category_slug,
        is_available=True
    ).order_by('-created_date')
    
    paginator = Paginator(products, 50)
    page = request.GET.get('page')
    paged_products = paginator.get_page(page)
    
    context = {
        'products': paged_products,
        'product_count': products.count(),
        'category_slug': category_slug
    }
    return render(request, 'store/store.html', context)

# -----------------------------
# Subcategory
# -----------------------------
def products_by_subcategory(request, subcategory_slug):
    products = Product.objects.filter(
        subsubcategory__subcategory__slug=subcategory_slug,
        is_available=True
    ).order_by('-created_date')
    
    paginator = Paginator(products, 50)
    page = request.GET.get('page')
    paged_products = paginator.get_page(page)
    
    context = {
        'products': paged_products,
        'product_count': products.count(),
        'subcategory_slug': subcategory_slug
    }
    return render(request, 'store/store.html', context)

# -----------------------------
# SubSubCategory
# -----------------------------
def products_by_subsubcategory(request, subsubcategory_slug):
    subsubcategory = get_object_or_404(SubSubCategory, slug=subsubcategory_slug)
    
    # Get products directly under this subsubcategory
    products = Product.objects.filter(subsubcategory=subsubcategory, is_available=True).order_by('-created_date')
    
    # Pagination
    paginator = Paginator(products, 50)
    page = request.GET.get('page')
    paged_products = paginator.get_page(page)
    
    context = {
        'products': paged_products,
        'product_count': products.count(),
        'subsubcategory': subsubcategory,
    }
    return render(request, 'store/store.html', context)


def search(request):
    if 'keyword' in request.GET:
        keyword = request.GET['keyword']
        if keyword:
            products = Product.objects.order_by('-created_date').filter(Q(description__icontains=keyword) | Q(product_name__icontains=keyword))
            product_count = products.count()
    context = {
        'products': products,
        'product_count': product_count,
    }
    return render(request, 'store/store.html', context)


def submit_review(request, product_id):
    url = request.META.get('HTTP_REFERER')
    if request.method == 'POST':
        try:
            reviews = ReviewRating.objects.get(user__id=request.user.id, product__id=product_id)
            form = ReviewForm(request.POST, instance=reviews)
            form.save()
            messages.success(request, 'Thank you! Your review has been updated.')
            return redirect(url)
        except ReviewRating.DoesNotExist:
            form = ReviewForm(request.POST)
            if form.is_valid():
                data = ReviewRating()
                data.subject = form.cleaned_data['subject']
                data.rating = form.cleaned_data['rating']
                data.review = form.cleaned_data['review']
                data.ip = request.META.get('REMOTE_ADDR')
                data.product_id = product_id
                data.user_id = request.user.id
                data.save()
                messages.success(request, 'Thank you! Your review has been submitted.')
                return redirect(url)

def product_detail(request, category_slug, subcategory_slug, subsubcategory_slug, product_slug):
    try:
        single_product = Product.objects.filter(
            subsubcategory__subcategory__category__slug=category_slug,
            subsubcategory__subcategory__slug=subcategory_slug,
            subsubcategory__slug=subsubcategory_slug,
            slug=product_slug
        ).first()

        # Check if product is in cart
        if request.user.is_authenticated:
            in_cart = CartItem.objects.filter(user=request.user, product=single_product).exists()
        else:
            in_cart = CartItem.objects.filter(cart__cart_id=_cart_id(request), product=single_product).exists()

    except Product.DoesNotExist:
        return redirect('store')

    # Check if user ordered the product
    orderproduct = None
    if request.user.is_authenticated:
        orderproduct = OrderProduct.objects.filter(user=request.user, product_id=single_product.id).exists()

    # Get reviews and gallery
    reviews = ReviewRating.objects.filter(product_id=single_product.id, status=True)
    product_gallery = ProductGallery.objects.filter(product_id=single_product.id)

    # Fetch variations
    variations = single_product.variation_set

    # Colors
    colors = variations.colors() if callable(getattr(variations, 'colors', None)) else []

    # Variants
    variants = variations.variant() if callable(getattr(variations, 'variant', None)) else []

    # Sizes: numeric first, then text
    sizes = []
    if callable(getattr(variations, 'sizes', None)):
        size_list = variations.sizes()
        numeric_sizes = []
        text_sizes = []
        for s in size_list:
            try:
                numeric_sizes.append((int(s.variation_value), s))
            except ValueError:
                text_sizes.append(s)
        numeric_sizes.sort(key=lambda x: x[0])
        sizes = [s[1] for s in numeric_sizes] + text_sizes

    context = {
        'single_product': single_product,
        'in_cart': in_cart,
        'orderproduct': orderproduct,
        'reviews': reviews,
        'product_gallery': product_gallery,
        'colors': colors,
        'sizes': sizes,
        'variants': variants,
    }

    return render(request, 'store/product_detail.html', context)

