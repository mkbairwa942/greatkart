from .models import Category

def menu_links(request):
    links = Category.objects.prefetch_related('subcategories__subsubcategories').all()
    return dict(links=links)
