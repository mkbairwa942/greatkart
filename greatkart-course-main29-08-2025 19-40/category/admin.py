from django.contrib import admin
from .models import Category,SubCategory,SubSubCategory

# Register your models here.

class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('category_name',)}
    list_display = ('category_name', 'slug')

admin.site.register(Category, CategoryAdmin)

class SubCategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('subcategory_name',)}
    list_display = ('subcategory_name', 'slug')

admin.site.register(SubCategory, SubCategoryAdmin)

class SubSubCategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('subsubcategory_name',)}
    list_display = ('subsubcategory_name', 'slug')

admin.site.register(SubSubCategory, SubSubCategoryAdmin)
