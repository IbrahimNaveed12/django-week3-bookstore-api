from django.urls import path
from rest_framework.routers import DefaultRouter
from .viewsets import BookViewSet, MeView

router = DefaultRouter()
router.register('books', BookViewSet)

urlpatterns = [
    path('me/', MeView.as_view(), name='api_me'),
]
urlpatterns += router.urls
