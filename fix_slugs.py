import os
import django
import sys
from django.utils.text import slugify

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onlinestore.settings')
django.setup()

from products.models import Category, Product

def fix_slugs():
    print("Исправление slug'ов...")
    
    # Исправляем slug'и категорий
    categories = Category.objects.all()
    for category in categories:
        if not category.slug or category.slug.startswith('-'):
            # Создаем правильный slug
            base_slug = slugify(category.name)
            slug = base_slug
            counter = 1
            
            # Проверяем уникальность
            while Category.objects.filter(slug=slug).exclude(id=category.id).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            
            category.slug = slug
            category.save()
            print(f'Исправлен slug для категории "{category.name}": {category.slug}')
    
    # Исправляем slug'и товаров
    products = Product.objects.all()
    for product in products:
        if not product.slug:
            base_slug = slugify(product.name)
            slug = base_slug
            counter = 1
            
            while Product.objects.filter(slug=slug).exclude(id=product.id).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            
            product.slug = slug
            product.save()
            print(f'Исправлен slug для товара "{product.name}": {product.slug}')
    
    print("Slug'ы успешно исправлены!")

if __name__ == '__main__':
    fix_slugs()