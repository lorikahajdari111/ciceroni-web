from rest_framework import serializers

from .models import Landmark, PlaceImage, BlogPost, Comment, ContactMessage


class LandmarkSerializer(serializers.ModelSerializer):
    """Shapes Landmark data for both:
    - the public AI photo-recognition feature (tour-guide.js), which reads
      id/name/category/description/descriptionShort/search/keywords/etc.
    - the admin dashboard, which additionally needs the numeric `pk` to
      edit/delete a specific landmark.
    """

    id = serializers.CharField(source='slug', read_only=True)
    pk = serializers.IntegerField(source='id', read_only=True)
    descriptionShort = serializers.CharField(
        source='description_short', required=False, allow_blank=True
    )
    search = serializers.CharField(
        source='search_query', required=False, allow_blank=True
    )
    gallery = serializers.SerializerMethodField()

    def get_gallery(self, obj):
        """All extra reference photos for this landmark (from PlaceImage),
        used to train the AI recognizer on multiple angles/distances of the
        same place, not just the single cover photo."""
        request = self.context.get('request')
        urls = []
        for place_image in obj.gallery.all():
            if not place_image.image:
                continue
            url = place_image.image.url
            if request is not None:
                url = request.build_absolute_uri(url)
            urls.append(url)
        return urls

    class Meta:
        model = Landmark
        fields = [
            'pk', 'id', 'name', 'category', 'description', 'descriptionShort',
            'purpose', 'history', 'year', 'importance', 'location', 'hours',
            'search', 'keywords', 'photo', 'gallery', 'slug',
        ]


class PlaceImageSerializer(serializers.ModelSerializer):
    """Used by the dashboard to upload/list/delete extra reference photos
    (different angles/distances) for a landmark's gallery, which the AI
    recognizer trains on in addition to the landmark's main photo."""

    class Meta:
        model = PlaceImage
        fields = ['id', 'landmark', 'image']


class BlogPostSerializer(serializers.ModelSerializer):
    """Serializer for blog posts in the admin dashboard."""

    class Meta:
        model = BlogPost
        fields = ['pk', 'id', 'title', 'slug', 'content', 'excerpt', 'author', 
                  'category', 'image', 'created_at', 'updated_at', 'is_published']


class CommentSerializer(serializers.ModelSerializer):
    """Serializer for comments in the admin dashboard."""
    blog_post_title = serializers.CharField(source='blog_post.title', read_only=True)

    class Meta:
        model = Comment
        fields = ['pk', 'id', 'blog_post', 'blog_post_title', 'name', 'email', 
                  'message', 'created_at', 'is_approved']


class ContactMessageSerializer(serializers.ModelSerializer):
    """Serializer for messages sent by visitors/tourists through the public
    contact form (/contact/). Used by the admin dashboard to list, mark
    as read, and delete these messages."""

    class Meta:
        model = ContactMessage
        fields = ['pk', 'id', 'name', 'email', 'subject', 'message',
                  'created_at', 'is_read']
