from config.routers import OptionalSlashRouter
from .views import BudgetViewSet

router = OptionalSlashRouter()
router.register("budgets", BudgetViewSet, basename="budget")
urlpatterns = router.urls