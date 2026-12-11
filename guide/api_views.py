from django.contrib.auth import authenticate
from rest_framework import permissions, status, viewsets
from rest_framework.authtoken.models import Token
from rest_framework.decorators import api_view, permission_classes
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.response import Response

from .models import Landmark, PlaceImage, BlogPost, Comment, ContactMessage
from .serializers import (
    LandmarkSerializer, PlaceImageSerializer, BlogPostSerializer, CommentSerializer,
    ContactMessageSerializer,
)


class IsStaffOnly(permissions.BasePermission):
    """Only logged-in staff accounts (the admin dashboard) may read or
    write. Visitor contact messages are created through the public
    `contact` view (a plain form POST), never through this API, so this
    endpoint has no need for public read/write access."""

    def has_permission(self, request, view):
        return bool(
            request.user
            and request.user.is_authenticated
            and request.user.is_staff
        )


class IsStaffOrReadOnly(permissions.BasePermission):
    """Anyone can read landmarks (needed by the public photo-recognition
    feature). Only logged-in staff accounts (the admin dashboard) can
    create, edit, or delete them."""

    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return bool(
            request.user
            and request.user.is_authenticated
            and request.user.is_staff
        )


class LandmarkViewSet(viewsets.ModelViewSet):
    queryset = Landmark.objects.all()
    serializer_class = LandmarkSerializer
    permission_classes = [IsStaffOrReadOnly]
    parser_classes = [MultiPartParser, FormParser, JSONParser]


class PlaceImageViewSet(viewsets.ModelViewSet):
    """Gallery photos (extra angles/distances) for a landmark. The public
    photo-recognition feature reads these through Landmark.gallery; the
    admin dashboard uses this endpoint directly to upload/list/delete them,
    one photo at a time, so any number of photos can be added per landmark.
    """
    serializer_class = PlaceImageSerializer
    permission_classes = [IsStaffOrReadOnly]
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def get_queryset(self):
        queryset = PlaceImage.objects.all().order_by('id')
        landmark_id = self.request.query_params.get('landmark')
        if landmark_id:
            queryset = queryset.filter(landmark_id=landmark_id)
        return queryset


@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def login_view(request):
    """Used by the Vue admin dashboard's Login page. Only Django accounts
    with is_staff=True (e.g. created with `createsuperuser`) may log in."""
    username = request.data.get('username')
    password = request.data.get('password')
    user = authenticate(username=username, password=password)

    if user is None or not user.is_staff:
        return Response(
            {'detail': 'Invalid credentials, or this account is not an admin account.'},
            status=status.HTTP_401_UNAUTHORIZED,
        )

    token, _ = Token.objects.get_or_create(user=user)
    return Response({
        'token': token.key,
        'username': user.username,
        'is_staff': user.is_staff,
    })


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def logout_view(request):
    if hasattr(request.user, 'auth_token'):
        request.user.auth_token.delete()
    return Response({'detail': 'Logged out.'})


class BlogPostViewSet(viewsets.ModelViewSet):
    queryset = BlogPost.objects.all()
    serializer_class = BlogPostSerializer
    permission_classes = [IsStaffOrReadOnly]
    parser_classes = [MultiPartParser, FormParser, JSONParser]


class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [IsStaffOrReadOnly]
    parser_classes = [FormParser, JSONParser]

    def get_queryset(self):
        queryset = Comment.objects.all().order_by('-created_at')
        blog_post = self.request.query_params.get('blog_post')
        if blog_post:
            queryset = queryset.filter(blog_post_id=blog_post)
        return queryset


class ContactMessageViewSet(viewsets.ModelViewSet):
    """Messages sent by visitors/tourists through the public contact form.
    Staff-only: list, mark as read (PATCH is_read), delete."""

    queryset = ContactMessage.objects.all().order_by('-created_at')
    serializer_class = ContactMessageSerializer
    permission_classes = [IsStaffOnly]
    parser_classes = [FormParser, JSONParser]
