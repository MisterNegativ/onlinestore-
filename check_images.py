import os
import django
from django.conf import settings

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'onlinestore.settings')
django.setup()

def check_image_files():
    """Проверяет существование файлов изображений"""
    image_paths = {
        'Смартфоны': 'media/categories/smartphones.jpg',
        'Ноутбуки': 'media/categories/laptops.jpg',
        'Телевизоры': 'media/categories/tvs.png',
        'Наушники': 'media/categories/headphones.png',
        'Аксессуары': 'media/categories/accessories.jpg',
    }
    
    print("Проверка файлов изображений...")
    
    for category, path in image_paths.items():
        if os.path.exists(path):
            print(f"✅ {category}: {path} - существует")
        else:
            print(f"❌ {category}: {path} - не найден")
    
    # Проверяем медиа папку
    media_dir = settings.MEDIA_ROOT
    if os.path.exists(media_dir):
        print(f"✅ Медиа папка: {media_dir} - существует")
    else:
        print(f"❌ Медиа папка: {media_dir} - не существует")

if __name__ == '__main__':
    check_image_files()