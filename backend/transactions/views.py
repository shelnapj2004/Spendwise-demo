from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from .models import Category, Expense, Income
from .serializers import CategorySerializer, ExpenseSerializer, IncomeSerializer


class OwnedModelViewSet(viewsets.ModelViewSet):
    """Every user only sees and changes their own records."""

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class CategoryViewSet(OwnedModelViewSet):
    serializer_class = CategorySerializer

    def get_queryset(self):
        qs = Category.objects.filter(user=self.request.user)
        t = self.request.query_params.get("type")
        return qs.filter(type=t) if t else qs


class _TransactionViewSet(OwnedModelViewSet):
    model = None

    def get_queryset(self):
        p = self.request.query_params
        qs = self.model.objects.filter(user=self.request.user).select_related("category")
        if p.get("month"):
            qs = qs.filter(date__month=p["month"])
        if p.get("year"):
            qs = qs.filter(date__year=p["year"])
        if p.get("category"):
            qs = qs.filter(category_id=p["category"])
        if p.get("search"):
            qs = qs.filter(note__icontains=p["search"])
        return qs


class IncomeViewSet(_TransactionViewSet):
    model = Income
    serializer_class = IncomeSerializer


class ExpenseViewSet(_TransactionViewSet):
    model = Expense
    serializer_class = ExpenseSerializer

    def get_queryset(self):
        qs = super().get_queryset()
        pm = self.request.query_params.get("payment_method")
        return qs.filter(payment_method=pm) if pm else qs