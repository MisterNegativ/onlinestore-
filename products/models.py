from django.db import models
from django.contrib.auth import get_user_model
from django.urls import reverse
from django.utils.text import slugify


User = get_user_model()

class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name='Название')
    slug = models.SlugField(max_length=100, unique=True, verbose_name='URL', blank=True)
    description = models.TextField(blank=True, verbose_name='Описание')
    image = models.ImageField(upload_to='categories/', blank=True, null=True, verbose_name='Изображение')
    
    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
        ordering = ['name']
    
    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):
        if not self.slug:
            # Создаем базовый slug
            base_slug = slugify(self.name)
            slug = base_slug
            counter = 1
            
            # Проверяем уникальность slug
            while Category.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            
            self.slug = slug
        super().save(*args, **kwargs)
    
    def get_absolute_url(self):
        return reverse('products_by_category', kwargs={'category_slug': self.slug})
    
    def get_icon(self):
        """Возвращает класс иконки FontAwesome"""
        icon_mapping = {
            'Смартфоны': 'fas fa-mobile-alt',
            'Ноутбуки': 'fas fa-laptop',
            'Телевизоры': 'fas fa-tv',
            'Наушники': 'fas fa-headphones',
            'Аксессуары': 'fas fa-keyboard',
            'Компьютеры': 'fas fa-desktop',
            'Планшеты': 'fas fa-tablet-alt',
            'Фотоаппараты': 'fas fa-camera',
            'Игры': 'fas fa-gamepad',
            'Аудио': 'fas fa-music',
            'Кухня': 'fas fa-utensils',
            'Одежда': 'fas fa-tshirt',
            'Обувь': 'fas fa-shoe-prints',
            'Спорт': 'fas fa-running',
            'Красота': 'fas fa-spa',
            'Здоровье': 'fas fa-heart',
            'Дом': 'fas fa-home',
            'Садоводство': 'fas fa-seedling',
            'Авто': 'fas fa-car',
            'Дети': 'fas fa-baby',
            'Книги': 'fas fa-book',
            'Канцелярия': 'fas fa-pencil-alt',
        }
        return icon_mapping.get(self.name, 'fas fa-box')
        

class Product(models.Model):
    name = models.CharField(max_length=200, verbose_name='Название')
    slug = models.SlugField(max_length=200, unique=True, verbose_name='URL')
    description = models.TextField(verbose_name='Описание')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Цена')
    old_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True, verbose_name='Старая цена')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products', verbose_name='Категория')
    image = models.ImageField(upload_to='products/', verbose_name='Основное изображение')
    stock = models.IntegerField(default=0, verbose_name='Количество на складе')
    available = models.BooleanField(default=True, verbose_name='Доступен')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата обновления')
    
    class Meta:
        verbose_name = 'Товар'
        verbose_name_plural = 'Товары'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        return reverse('product_detail', kwargs={'product_slug': self.slug})
    
    def get_discount_percent(self):
        if self.old_price:
            return int((1 - self.price / self.old_price) * 100)
        return 0
    
    def get_image_url(self):
            """Возвращает URL изображения товара с fallback"""
            try:
                if self.image and hasattr(self.image, 'url'):
                    return self.image.url
            except ValueError:
                # Если изображение есть в базе, но файл отсутствует
                pass
            
            # Fallback изображения по категориям
            category_images = {
                'Смартфоны': 'https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=400&h=300&fit=crop',
                'Ноутбуки': 'https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=400&h=300&fit=crop',
                'Телевизоры': 'https://images.unsplash.com/photo-1593359677879-a4bb92f829d1?w=400&h=300&fit=crop',
                'Наушники': 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=400&h=300&fit=crop',
                'Аксессуары': 'https://images.unsplash.com/photo-1546868871-7041f2a55e12?w=400&h=300&fit=crop',
            }
            
            return category_images.get(self.category.name, 'https://images.unsplash.com/photo-1556655842-7c6cda2c7f55?w=400&h=300&fit=crop')

class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='products/additional/')
    alt_text = models.CharField(max_length=100, blank=True)
    
    def __str__(self):
        return f"Изображение для {self.product.name}"

class Review(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)])
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Отзыв от {self.user.username} для {self.product.name}"