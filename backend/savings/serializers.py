from django.db.models import Sum
from rest_framework import serializers
from .models import SavingsContribution, SavingsGoal


class ContributionSerializer(serializers.ModelSerializer):
    class Meta:
        model = SavingsContribution
        fields = ("id", "amount", "date")


class GoalSerializer(serializers.ModelSerializer):
    saved_amount = serializers.SerializerMethodField()
    remaining = serializers.SerializerMethodField()
    progress = serializers.SerializerMethodField()

    class Meta:
        model = SavingsGoal
        fields = ("id", "title", "target_amount", "deadline",
                  "saved_amount", "remaining", "progress")

    def _saved(self, obj):
        return obj.contributions.aggregate(s=Sum("amount"))["s"] or 0

    def get_saved_amount(self, obj):
        return self._saved(obj)

    def get_remaining(self, obj):
        return max(obj.target_amount - self._saved(obj), 0)

    def get_progress(self, obj):
        return min(round(float(self._saved(obj)) / float(obj.target_amount) * 100, 1), 100)