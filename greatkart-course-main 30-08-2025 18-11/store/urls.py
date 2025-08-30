# from django.urls import path
# from . import views

# urlpatterns = [
#     path('', views.store, name='store'),
#     path('category/<slug:category_slug>/', views.products_by_category, name='products_by_category'),
#     path('category/<slug:category_slug>/<slug:subcategory_slug>/<slug:subsubcategory_slug>/<slug:product_slug>/',
#          views.product_detail, name='product_detail'),
#     path('search/', views.search, name='search'),
#     path('submit_review/<int:product_id>/', views.submit_review, name='submit_review'),
# ]

from django.urls import path
from . import views

urlpatterns = [
    path('', views.store, name='store'),

    # Category
    path('category/<slug:category_slug>/', views.products_by_category, name='products_by_category'),

    # Subcategory
    path('subcategory/<slug:subcategory_slug>/', views.products_by_subcategory, name='products_by_subcategory'),

    # SubSubCategory
    path('subsubcategory/<slug:subsubcategory_slug>/', views.products_by_subsubcategory, name='products_by_subsubcategory'),

    # Product Detail
    path('category/<slug:category_slug>/<slug:subcategory_slug>/<slug:subsubcategory_slug>/<slug:product_slug>/',
         views.product_detail, name='product_detail'),

    path('search/', views.search, name='search'),
    path('submit_review/<int:product_id>/', views.submit_review, name='submit_review'),
]
