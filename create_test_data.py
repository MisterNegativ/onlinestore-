import os
import django
import sys
from django.utils.text import slugify

# Добавляем путь к проекту в Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Настраиваем Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onlinestore.settings')
django.setup()

from products.models import Category, Product
from accounts.models import CustomUser
from django.contrib.auth.hashers import make_password

def create_test_data():
    print("Создание тестовых данных...")
    
    # Создаем тестовых пользователей
    users_data = [
        {
            'username': 'admin',
            'email': 'admin@example.com',
            'password': 'admin123',
            'user_type': 'admin',
            'is_staff': True,
            'is_superuser': True
        },
        {
            'username': 'customer1',
            'email': 'customer1@example.com',
            'password': 'password123',
            'user_type': 'customer',
            'phone': '+77771234567'
        },
        {
            'username': 'customer2',
            'email': 'customer2@example.com',
            'password': 'password123',
            'user_type': 'customer',
            'phone': '+77777654321'
        }
    ]
    
    for user_data in users_data:
        try:
            user, created = CustomUser.objects.get_or_create(
                username=user_data['username'],
                defaults={
                    'email': user_data['email'],
                    'password': make_password(user_data['password']),
                    'user_type': user_data['user_type'],
                    'is_staff': user_data.get('is_staff', False),
                    'is_superuser': user_data.get('is_superuser', False),
                    'phone': user_data.get('phone', '')
                }
            )
            if created:
                print(f'Создан пользователь: {user.username}')
            else:
                print(f'Пользователь уже существует: {user.username}')
        except Exception as e:
            print(f'Ошибка при создании пользователя {user_data["username"]}: {e}')
    
    # Создаем категории с обработкой ошибок slug
    categories_data = [
        {'name': 'Смартфоны', 'description': 'Мобильные телефоны и гаджеты'},
        {'name': 'Ноутбуки', 'description': 'Ноутбуки и ультрабуки'},
        {'name': 'Телевизоры', 'description': 'Телевизоры и мониторы'},
        {'name': 'Наушники', 'description': 'Аудиотехника и наушники'},
        {'name': 'Аксессуары', 'description': 'Аксессуары для техники'},
    ]
    
    categories = {}
    for cat_data in categories_data:
        try:
            # Пытаемся найти существующую категорию
            category = Category.objects.filter(name=cat_data['name']).first()
            
            if category:
                print(f'Категория уже существует: {category.name}')
                categories[cat_data['name']] = category
            else:
                # Создаем новую категорию с уникальным slug
                slug_base = slugify(cat_data['name'])
                slug = slug_base
                counter = 1
                
                # Проверяем уникальность slug
                while Category.objects.filter(slug=slug).exists():
                    slug = f"{slug_base}-{counter}"
                    counter += 1
                
                category = Category.objects.create(
                    name=cat_data['name'],
                    slug=slug,
                    description=cat_data['description']
                )
                print(f'Создана категория: {category.name} (slug: {category.slug})')
                categories[cat_data['name']] = category
                
        except Exception as e:
            print(f'Ошибка при создании категории {cat_data["name"]}: {e}')
    
    # Создаем товары
    products_data = [
        {
            'name': 'iPhone 13 Pro',
            'description': 'Флагманский смартфон Apple с улучшенной камерой и дисплеем Super Retina XDR.',
            'price': 450000,
            'old_price': 480000,
            'category': 'Смартфоны',
            'stock': 15,
        },
        {
            'name': 'Samsung Galaxy S21',
            'description': 'Мощный Android-смартфон с потрясающим дисплеем и камерой.',
            'price': 320000,
            'old_price': 350000,
            'category': 'Смартфоны',
            'stock': 20,
        },
        {
            'name': 'Xiaomi Mi 11',
            'description': 'Флагманский смартфон с лучшим соотношением цены и качества.',
            'price': 280000,
            'category': 'Смартфоны',
            'stock': 25,
        },
        {
            'name': 'MacBook Air M1',
            'description': 'Легкий и мощный ноутбук от Apple с чипом M1.',
            'price': 550000,
            'category': 'Ноутбуки',
            'stock': 8,
        },
        {
            'name': 'MacBook Pro 16"',
            'description': 'Профессиональный ноутбук для работы и творчества.',
            'price': 850000,
            'old_price': 900000,
            'category': 'Ноутбуки',
            'stock': 5,
        },
        {
            'name': 'Sony WH-1000XM4',
            'description': 'Беспроводные наушники с шумоподавлением.',
            'price': 120000,
            'old_price': 140000,
            'category': 'Наушники',
            'stock': 30,
        },
        {
            'name': 'Samsung QLED 55"',
            'description': 'Телевизор с технологией QLED и потрясающим качеством изображения.',
            'price': 350000,
            'category': 'Телевизоры',
            'stock': 12,
        },
        {
            'name': 'Чехол для iPhone',
            'description': 'Качественный защитный чехол для iPhone.',
            'price': 5000,
            'category': 'Аксессуары',
            'stock': 100,
        },
    ]
    
    for prod_data in products_data:
        try:
            category = categories.get(prod_data['category'])
            if not category:
                print(f'Категория {prod_data["category"]} не найдена, пропускаем товар {prod_data["name"]}')
                continue
            
            # Проверяем существование товара
            existing_product = Product.objects.filter(name=prod_data['name']).first()
            
            if existing_product:
                print(f'Товар уже существует: {existing_product.name}')
            else:
                # Создаем slug для товара
                slug_base = slugify(prod_data['name'])
                slug = slug_base
                counter = 1
                
                while Product.objects.filter(slug=slug).exists():
                    slug = f"{slug_base}-{counter}"
                    counter += 1
                
                product = Product.objects.create(
                    name=prod_data['name'],
                    slug=slug,
                    description=prod_data['description'],
                    price=prod_data['price'],
                    old_price=prod_data.get('old_price'),
                    category=category,
                    stock=prod_data['stock'],
                    available=True
                )
                print(f'Создан товар: {product.name} - {product.price} ₸')
                
        except Exception as e:
            print(f'Ошибка при создании товара {prod_data["name"]}: {e}')
    
    print("\nТестовые данные успешно созданы!")
    print("\nДанные для входа:")
    print("Админ: admin / admin123")
    print("Пользователь: customer1 / password123")
    print("Пользователь: customer2 / password123")

if __name__ == '__main__':
    create_test_data()