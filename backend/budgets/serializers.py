from django.db.models import Sum
from rest_framework import serializers
from transactions.models import Expense
from .models import Budget


class BudgetSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source="category.name", read_only=True)
    spent = serializers.SerializerMethodField()
    remaining = serializers.SerializerMethodField()
    exceeded = serializers.SerializerMethodField()

    class Meta:
        model = Budget
        fields = ("id", "category", "category_name", "amount", "month", "year",
                  "spent", "remaining", "exceeded")

    def validate_month(self, value):
        if not 1 <= value <= 12:
            raise serializers.ValidationError("Month must be between 1 and 12.")
        return value

    def validate_category(self, category):
        user = self.context["request"].user
        if category.user_id != user.id or category.type != "expense":
            raise serializers.ValidationError("Choose one of your expense categories.")
        return category

    def validate(self, data):
        user = self.context["request"].user
        qs = Budget.objects.filter(
            user=user,
            category=data.get("category", getattr(self.instance, "category", None)),
            month=data.get("month", getattr(self.instance, "month", None)),
            year=data.get("year", getattr(self.instance, "year", None)),
        )
        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise serializers.ValidationError("A budget for this category and month already exists.")
        return data

    def _spent(self, obj):
        return Expense.objects.filter(
            user=obj.user, category=obj.category,
            date__month=obj.month, date__year=obj.year,
        ).aggregate(s=Sum("amount"))["s"] or 0

    def get_spent(self, obj):
        return self._spent(obj)

    def get_remaining(self, obj):
        return obj.amount - self._spent(obj)

    def get_exceeded(self, obj):
        return self._spent(obj) > obj.amount