from django.urls import path
from .views import DashboardSummaryView, MonthlyReportView

urlpatterns = [
    path("dashboard/summary", DashboardSummaryView.as_view()),
    path("reports/monthly", MonthlyReportView.as_view()),
]