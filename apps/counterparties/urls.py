from rest_framework.routers import DefaultRouter

from .views import ContactViewSet, CounterpartyViewSet

router = DefaultRouter()
router.register(r"counterparties", CounterpartyViewSet, basename="counterparty")
router.register(r"contacts", ContactViewSet, basename="contact")

urlpatterns = router.urls
