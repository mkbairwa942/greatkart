# from django.db import models
# from django.urls import reverse

# # Create your models here.

# class Category(models.Model):
#     category_name = models.CharField(max_length=50, unique=True)
#     slug = models.SlugField(max_length=100, unique=True)
#     description = models.TextField(max_length=255, blank=True)
#     cat_image = models.ImageField(upload_to='photos/categories', blank=True)

#     class Meta:
#         verbose_name = 'category'
#         verbose_name_plural = 'categories'

#     def get_url(self):
#             return reverse('products_by_category', args=[self.slug])

#     def __str__(self):
#         return self.category_name

from django.db import models
from django.urls import reverse

class Category(models.Model):
    category_name = models.CharField(max_length=50, unique=True)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField(max_length=255, blank=True)
    cat_image = models.ImageField(upload_to='photos/categories', blank=True)

    class Meta:
        verbose_name = 'category'
        verbose_name_plural = 'categories'

    def get_url(self):
        return reverse('products_by_category', args=[self.slug])

    def __str__(self):
        return self.category_name


class SubCategory(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='subcategories')
    subcategory_name = models.CharField(max_length=50, unique=True)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField(max_length=255, blank=True)
    subcat_image = models.ImageField(upload_to='photos/subcategories', blank=True)

    class Meta:
        verbose_name = 'subcategory'
        verbose_name_plural = 'subcategories'

    def get_url(self):
        return reverse('products_by_subcategory', args=[self.category.slug, self.slug])

    def __str__(self):
        return f"{self.category.category_name} → {self.subcategory_name}"


class SubSubCategory(models.Model):
    subcategory = models.ForeignKey(SubCategory, on_delete=models.CASCADE, related_name='subsubcategories')
    subsubcategory_name = models.CharField(max_length=50, unique=True)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField(max_length=255, blank=True)
    subsubcat_image = models.ImageField(upload_to='photos/subsubcategories', blank=True)

    class Meta:
        verbose_name = 'subsubcategory'
        verbose_name_plural = 'subsubcategories'

    def get_url(self):
        return reverse('products_by_subsubcategory', args=[
            self.subcategory.category.slug,
            self.subcategory.slug,
            self.slug
        ])

    def __str__(self):
        return f"{self.subcategory.category.category_name} → {self.subcategory.subcategory_name} → {self.subsubcategory_name}"
