from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from .models import Budget
from .serializers import BudgetSerializer


class BudgetViewSet(viewsets.ModelViewSet):
    serializer_class = BudgetSerializer

    def get_queryset(self):
        p = self.request.query_params
        qs = Budget.objects.filter(user=self.request.user).select_related("category")
        if p.get("month"):
            qs = qs.filter(month=p["month"])
        if p.get("year"):
            qs = qs.filter(year=p["year"])
        return qs

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)