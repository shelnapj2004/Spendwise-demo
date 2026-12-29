from rest_framework.routers import DefaultRouter


class OptionalSlashRouter(DefaultRouter):
    """Accepts both /api/expenses and /api/expenses/."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.trailing_slash = "/?"