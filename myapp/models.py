import uuid

from django.db import models


def generate_unique_path(instance, filename):
    ext = filename.split('.')[-1]
    new_filename = f'{uuid.uuid4()}.{ext}'
    return f'products/{new_filename}'
CATEGORIES = [
    ('Food','Food'),
    ('Snacks','Snacks'),
    ('Beverages','Beverages'),
    ('Cereals','Cereals'),
    ('Hardware','Hardware'),

]

# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=50)
    code = models.CharField(max_length=50,unique=True)
    cost = models.DecimalField(max_digits=10,decimal_places=2)
    price = models.DecimalField(max_digits=10,decimal_places=2)
    discount = models.IntegerField(default=0)
    for_sale = models.BooleanField(default=True)
    category = models.CharField(max_length=50, choices = CATEGORIES)
    pic =models.ImageField(upload_to=generate_unique_path, default='products/default.jpg')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'product'

# whenever changes are made in the models.py always run migrations as follows
# Run migrations
# python manage.py makemigrations
# python manage.py migrate
# python manage.py createsuperuser



