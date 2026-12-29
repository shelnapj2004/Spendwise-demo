from django.urls import re_path
from .views import DashboardSummaryView, MonthlyReportView

urlpatterns = [
    re_path(r"^dashboard/summary/?$", DashboardSummaryView.as_view()),
    re_path(r"^reports/monthly/?$", MonthlyReportView.as_view()),
]