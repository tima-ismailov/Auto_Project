from django.db import models

class Car(models.Model):
    BRAND_CHOICES = [
        ('Toyota', 'Toyota'),
        ('BMW', 'BMW'),
        ('Mercedes', 'Mercedes'),
        ('Audi', 'Audi'),
        ('Hyundai', 'Hyundai'),
    ]

    brand = models.CharField(max_length=50, choices=BRAND_CHOICES)
    model = models.CharField(max_length=100)
    year = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    body_type = models.CharField(max_length=50, blank=True)
    engine = models.CharField(max_length=50, blank=True)
    transmission = models.CharField(max_length=50, blank=True)
    mileage = models.PositiveIntegerField(default=0)
    color = models.CharField(max_length=50, blank=True)
    image = models.ImageField(upload_to='cars/', blank=True, null=True)
    description = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.brand} {self.model} ({self.year})"
