from rest_framework import serializers
from .models import Category, Expense, Income


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ("id", "name", "type")


class _OwnedCategoryMixin:
    """Makes sure a category belongs to the logged-in user and has the right type."""
    category_type = None

    def validate_category(self, category):
        if category is None:
            return category
        user = self.context["request"].user
        if category.user_id != user.id:
            raise serializers.ValidationError("Invalid category.")
        if category.type != self.category_type:
            raise serializers.ValidationError(f"Category must be of type '{self.category_type}'.")
        return category


class IncomeSerializer(_OwnedCategoryMixin, serializers.ModelSerializer):
    category_type = "income"
    category_name = serializers.CharField(source="category.name", read_only=True)

    class Meta:
        model = Income
        fields = ("id", "title", "category", "category_name", "amount", "source", "date", "note")

class ExpenseSerializer(_OwnedCategoryMixin, serializers.ModelSerializer):
    category_type = "expense"
    category_name = serializers.CharField(source="category.name", read_only=True)

    class Meta:
        model = Expense
        fields = ("id", "title", "category", "category_name", "amount", "payment_method", "date", "note")