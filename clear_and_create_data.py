import os
import django
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onlinestore.settings')
django.setup()

from products.models import Category, Product
from accounts.models import CustomUser

def clear_database():
    print("Очистка базы данных...")
    
    # Удаляем все товары
    Product.objects.all().delete()
    print("Удалены все товары")
    
    # Удаляем все категории
    Category.objects.all().delete()
    print("Удалены все категории")
    
    # Удаляем всех пользователей кроме суперпользователей
    CustomUser.objects.filter(is_superuser=False).delete()
    print("Удалены обычные пользователи")

if __name__ == '__main__':
    clear_database()
    # Затем запустите create_test_data.py