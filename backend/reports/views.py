from datetime import date
from decimal import Decimal

from django.db.models import Sum
from rest_framework.response import Response
from rest_framework.views import APIView

from savings.models import SavingsContribution, SavingsGoal
from transactions.models import Expense, Income


def _total(model, user, **filters):
    return model.objects.filter(user=user, **filters).aggregate(s=Sum("amount"))["s"] or Decimal("0")


class DashboardSummaryView(APIView):
    def get(self, request):
        today = date.today()
        try:
            month = int(request.query_params.get("month", today.month))
            year = int(request.query_params.get("year", today.year))
        except ValueError:
            return Response({"detail": "month and year must be numbers."}, status=400)
        if not 1 <= month <= 12:
            return Response({"detail": "month must be between 1 and 12."}, status=400)

        user = request.user
        period = {"date__month": month, "date__year": year}
        income = _total(Income, user, **period)
        expenses = _total(Expense, user, **period)
        balance = income - expenses
        savings_rate = round(float(balance / income * 100), 1) if income else 0

        by_category = (
            Expense.objects.filter(user=user, **period)
            .values("category__name")
            .annotate(total=Sum("amount"))
            .order_by("-total")
        )

        recent = [
            {"type": "income", "id": i.id, "title": i.title,
             "category": i.category.name if i.category else None,
             "amount": i.amount, "date": i.date, "note": i.note, "payment_method": None}
            for i in Income.objects.filter(user=user).select_related("category")[:5]
        ] + [
            {"type": "expense", "id": e.id, "title": e.title,
             "category": e.category.name if e.category else None,
             "amount": e.amount, "date": e.date, "note": e.note,
             "payment_method": e.payment_method}
            for e in Expense.objects.filter(user=user).select_related("category")[:5]
        ]
        recent.sort(key=lambda r: (r["date"], r["id"]), reverse=True)

        total_saved = (
            SavingsContribution.objects.filter(goal__user=user)
            .aggregate(s=Sum("amount"))["s"] or Decimal("0")
        )
        savings_target = (
            SavingsGoal.objects.filter(user=user)
            .aggregate(s=Sum("target_amount"))["s"] or Decimal("0")
        )

        return Response({
            "month": month,
            "year": year,
            "total_income": income,
            "total_expenses": expenses,
            "balance": balance,
            "savings_rate": savings_rate,
            "total_savings": total_saved,
            "savings_target": savings_target,
            "expenses_by_category": [
                {"category": r["category__name"] or "Uncategorised", "total": r["total"]}
                for r in by_category
            ],
            "recent_transactions": recent[:5],
        })


class MonthlyReportView(APIView):
    def get(self, request):
        try:
            count = min(max(int(request.query_params.get("months", 6)), 1), 24)
        except ValueError:
            return Response({"detail": "months must be a number."}, status=400)

        today = date.today()
        year, month = today.year, today.month
        rows = []
        for _ in range(count):
            period = {"date__month": month, "date__year": year}
            income = _total(Income, request.user, **period)
            expenses = _total(Expense, request.user, **period)
            rows.append({"year": year, "month": month, "income": income,
                         "expenses": expenses, "saved": income - expenses})
            month -= 1
            if month == 0:
                month, year = 12, year - 1
        rows.reverse()

        n = len(rows)
        return Response({
            "months": rows,
            "average_income": round(sum(r["income"] for r in rows) / n, 2),
            "average_expenses": round(sum(r["expenses"] for r in rows) / n, 2),
        })