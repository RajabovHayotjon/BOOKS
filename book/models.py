from django.db import models

# Create your models here.
class Book(models.Model):
    name = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    pub_date = models.DateTimeField('date published')
    category = models.CharField(max_length=100)
    image = models.ImageField(upload_to='images/', null=True, blank=True)
    description = models.TextField()
    comment = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    language = models.CharField(max_length=100)
    count = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.name

class User(models.Model):
    Role_CHOICES = (
        ('user', 'User'),
        ('admin', 'Admin'),
    )
    full_name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=11, blank=True, null=True)
    joined_date = models.DateTimeField(auto_now_add=True)
    role = models.CharField(max_length=10, choices=Role_CHOICES, default='user')

    def __str__(self):
        return self.full_name

class Order(models.Model):
    status_choices = (
        ('pending', 'Pending'),
        ('completed', 'Completed'),
        ('canceled', 'Canceled'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders')
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='orders')
    quantity = models.PositiveIntegerField()
    status = models.CharField(max_length=10, choices=status_choices, default='pending')
    order_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user
