from config.routers import OptionalSlashRouter
from .views import GoalViewSet

router = OptionalSlashRouter()
router.register("savings/goals", GoalViewSet, basename="goal")
urlpatterns = router.urls