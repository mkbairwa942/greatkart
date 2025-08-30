# from django.shortcuts import render
# from store.models import Product, ReviewRating

# def home(request):
#     products = Product.objects.all().filter(is_available=True).order_by('created_date')

#     # Get the reviews
#     reviews = None
#     for product in products:
#         reviews = ReviewRating.objects.filter(product_id=product.id, status=True)

#     context = {
#         'products': products,
#         'reviews': reviews,
#     }
#     return render(request, 'home.html', context)

from django.core.paginator import Paginator
from django.shortcuts import render
from store.models import Product, ReviewRating

def home(request):
    products = Product.objects.filter(is_available=True).order_by('-created_date')

    # Pagination: 12 products per page
    paginator = Paginator(products, 48)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    # Fetch reviews (only for products on current page)
    reviews = ReviewRating.objects.filter(product__in=page_obj.object_list, status=True)

    context = {
        'products': page_obj,
        'reviews': reviews,
    }
    return render(request, 'home.html', context)
