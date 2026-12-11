from django.urls import include, path
from rest_framework.routers import DefaultRouter

from . import api_views

router = DefaultRouter()
router.register('landmarks', api_views.LandmarkViewSet, basename='landmark')
router.register('place-images', api_views.PlaceImageViewSet, basename='place-image')
router.register('blog-posts', api_views.BlogPostViewSet, basename='blog-post')
router.register('comments', api_views.CommentViewSet, basename='comment')
router.register('contact-messages', api_views.ContactMessageViewSet, basename='contact-message')

urlpatterns = [
    path('auth/login/', api_views.login_view, name='api_login'),
    path('auth/logout/', api_views.logout_view, name='api_logout'),
    path('', include(router.urls)),
]
