from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from .models import Category, Product


class StaticViewSitemap(Sitemap):
    protocol = 'https'
    priority = 0.5
    changefreq = 'monthly'

    def items(self):
        return ['home', 'about', 'contacts', 'delivery', 'catalog']

    def location(self, item):
        return reverse(item)


class CategorySitemap(Sitemap):
    protocol = 'https'
    priority = 0.8
    changefreq = 'weekly'

    def items(self):
        return Category.objects.all()

    def location(self, obj):
        return obj.get_absolute_url()


class ProductSitemap(Sitemap):
    protocol = 'https'
    priority = 0.6
    changefreq = 'weekly'

    def items(self):
        return Product.objects.select_related('category').all()

    def location(self, obj):
        return obj.get_absolute_url()

    def lastmod(self, obj):
        return obj.created_at