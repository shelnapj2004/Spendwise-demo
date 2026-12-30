from django.db import models

# Create your models here.
from decimal import Decimal
from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models

User = settings.AUTH_USER_MODEL
POSITIVE = [MinValueValidator(Decimal("0.01"))]


class Category(models.Model):
    TYPE_CHOICES = [("income", "Income"), ("expense", "Expense")]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="categories")
    name = models.CharField(max_length=50)
    type = models.CharField(max_length=7, choices=TYPE_CHOICES)

    class Meta:
        db_table = "categories"
        verbose_name_plural = "categories"
        unique_together = ("user", "name", "type")

    def __str__(self):
        return f"{self.name} ({self.type})"


class Income(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="incomes")
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    title = models.CharField(max_length=100, blank=True)
    amount = models.DecimalField(max_digits=12, decimal_places=2, validators=POSITIVE)
    source = models.CharField(max_length=100, blank=True)
    date = models.DateField()
    note = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "income"
        ordering = ["-date", "-id"]


class Expense(models.Model):
    PAYMENT_CHOICES = [
        ("cash", "Cash"), ("upi", "UPI"), ("card", "Card"),
        ("bank", "Bank transfer"), ("other", "Other"),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="expenses")
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    title = models.CharField(max_length=100, blank=True)
    amount = models.DecimalField(max_digits=12, decimal_places=2, validators=POSITIVE)
    payment_method = models.CharField(max_length=10, choices=PAYMENT_CHOICES, default="cash")
    date = models.DateField()
    note = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "expenses"
        ordering = ["-date", "-id"]