from django.db import models
from django.contrib.auth.models import User
from django.core.validators import RegexValidator
from django.utils import timezone

class Profile(models.Model):
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
        ('N', 'Prefer Not to Say')
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    fullname = models.CharField(max_length=100, default="")
    phone = models.CharField(
        max_length=15, 
        validators=[
            RegexValidator(
                regex=r'^(\+91)?[6-9]\d{9}$',
                message="Please enter a valid 10-digit Indian mobile number. Optional +91 prefix is allowed."
            )
        ]
    )
    address = models.TextField()
    is_staff = models.BooleanField(default=False)
    date_of_birth = models.DateField(null=True, blank=True)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, null=True, blank=True)
    
    def __str__(self):
        return self.user.username

    def get_full_name(self):
        return f"{self.user.first_name} {self.user.last_name}".strip()

class Address(models.Model):
    ADDRESS_TYPE_CHOICES = [
        ('HOME', 'Home'),
        ('WORK', 'Work'),
        ('SHIPPING', 'Shipping'),
        ('BILLING', 'Billing')
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='addresses')
    street = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)
    country = models.CharField(max_length=100, default='India')
    address_type = models.CharField(max_length=10, choices=ADDRESS_TYPE_CHOICES, default='HOME')
    is_primary = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.street}, {self.city}, {self.state} - {self.pincode}"

    class Meta:
        unique_together = ('user', 'is_primary')

class Supplier(models.Model):
    name = models.CharField(max_length=255)
    contact = models.CharField(
        max_length=15,
        validators=[
            RegexValidator(
                regex=r'^(\+91)?[6-9]\d{9}$',
                message="Please enter a valid 10-digit Indian mobile number. Optional +91 prefix is allowed."
            )
        ]
    )
    email = models.EmailField(unique=True)
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return self.name

class Category(models.Model):
    name = models.CharField(max_length=255, unique=True)
    description = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to='category_images/', blank=True, null=True) 
    
    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = "Categories"

class Medicine(models.Model):
    DOSAGE_FORM_CHOICES = [
        ('TABLET', 'Tablet'),
        ('CAPSULE', 'Capsule'),
        ('SYRUP', 'Syrup'),
        ('INJECTION', 'Injection'),
        ('CREAM', 'Cream'),
        ('OINTMENT', 'Ointment'),
        ('OTHER', 'Other')
    ]

    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='medicine_images/', blank=True, null=True)
    supplier = models.ForeignKey(Supplier, on_delete=models.SET_NULL, null=True, blank=True, related_name='medicines')
    company = models.CharField(max_length=100)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, related_name='medicines')
    
    dosage_form = models.CharField(max_length=20, choices=DOSAGE_FORM_CHOICES, null=True, blank=True)
    side_effects = models.TextField(null=True, blank=True)
    usage_instructions = models.TextField(null=True, blank=True)
    
    def __str__(self):
        return self.name

class Stock(models.Model):
    medicine = models.ForeignKey(Medicine, on_delete=models.CASCADE, related_name='stock')
    batch_number = models.CharField(max_length=50)
    manufacture_date = models.DateField()
    expiry_date = models.DateField()
    status = models.CharField(
        max_length=20,
        choices=[
            ('Available', 'Available'), 
            ('Expired', 'Expired'), 
            ('Out of Stock', 'Out of Stock'),
            ('Low Stock', 'Low Stock')
        ]
    )
    quantity = models.PositiveIntegerField()
    minimum_stock_level = models.PositiveIntegerField(default=10)
    
    def __str__(self):
        return f"{self.medicine.name} - {self.batch_number}"
    
    def save(self, *args, **kwargs):
        if self.expiry_date < timezone.now().date():
            self.status = 'Expired'
        elif self.quantity == 0:
            self.status = 'Out of Stock'
        elif self.quantity <= self.minimum_stock_level:
            self.status = 'Low Stock'
        else:
            self.status = 'Available'
        
        super().save(*args, **kwargs)


class AllowedPincode(models.Model):
    pincode = models.CharField(max_length=6, unique=True)
    area_name = models.CharField(max_length=100)
    
    def __str__(self):
        return self.pincode
    

class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders')
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(
        max_length=20,
        choices=[('Pending', 'Pending'), ('Confirmed', 'Confirmed'), ('Delivered', 'Delivered'), ('Cancelled', 'Cancelled')]
    )
    
    def __str__(self):
        return f"Order {self.id} - {self.user.username}"

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    medicine = models.ForeignKey(Medicine, on_delete=models.CASCADE, related_name='order_items')
    quantity = models.PositiveIntegerField()
    

    @property
    def sub_total(self):
        return self.medicine.price * self.quantity

    def __str__(self):
        return f"{self.medicine.name} - {self.quantity}"


class Cart(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="cart")
    medicine = models.ForeignKey(Medicine, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()

    @property
    def total(self):
        return self.medicine.price * self.quantity
    
    def __str__(self):
        return f"{self.user} | {self.medicine.name} | {self.quantity}"

class Payment(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='payments')
    payment_method = models.CharField(max_length=50)
    transaction_id = models.CharField(max_length=100, blank=True, null=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(
        max_length=20,
        choices=[('Pending', 'Pending'), ('Completed', 'Completed'), ('Failed', 'Failed')]
    )
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Payment {self.id} - {self.status}"
    
class Prescription(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='prescriptions')
    image = models.ImageField(upload_to='prescriptions/')
    reviewed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Prescription {self.id} - {self.user.username}"
    