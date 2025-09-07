import os
import django
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onlinestore.settings')
django.setup()

from products.models import Category, Product
from accounts.models import CustomUser

def check_data():
    print("Проверка данных...")
    
    print("\n=== КАТЕГОРИИ ===")
    categories = Category.objects.all()
    for category in categories:
        print(f"{category.name} (slug: {category.slug}) - {category.products.count()} товаров")
    
    print("\n=== ТОВАРЫ ===")
    products = Product.objects.all()
    for product in products:
        print(f"{product.name} - {product.price} ₸ (категория: {product.category.name})")
    
    print("\n=== ПОЛЬЗОВАТЕЛИ ===")
    users = CustomUser.objects.all()
    for user in users:
        print(f"{user.username} - {user.get_user_type_display()} - {user.email}")
    
    print(f"\nВсего: {categories.count()} категорий, {products.count()} товаров, {users.count()} пользователей")

if __name__ == '__main__':
    check_data()
    