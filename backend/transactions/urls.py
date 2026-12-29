from config.routers import OptionalSlashRouter
from .views import CategoryViewSet, ExpenseViewSet, IncomeViewSet

router = OptionalSlashRouter()
router.register("categories", CategoryViewSet, basename="category")
router.register("income", IncomeViewSet, basename="income")
router.register("expenses", ExpenseViewSet, basename="expense")
urlpatterns = router.urls