from rest_framework.routers import DefaultRouter
from .views import CategoryViewSet, ExpenseViewSet, IncomeViewSet

router = DefaultRouter(trailing_slash=False)
router.register("categories", CategoryViewSet, basename="category")
router.register("income", IncomeViewSet, basename="income")
router.register("expenses", ExpenseViewSet, basename="expense")
urlpatterns = router.urls