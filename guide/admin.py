from django.contrib import admin

from .models import (
    Category,
    Landmark,
    PlaceImage,
    Keyword,
    ScanHistory,
    BlogPost,
    Comment,
    ContactMessage,
    FAQ,
)


class PlaceImageInline(admin.TabularInline):
    model = PlaceImage
    extra = 1


class KeywordInline(admin.TabularInline):
    model = Keyword
    extra = 3


@admin.register(Landmark)
class LandmarkAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "location", "updated_at")
    list_filter = ("category",)
    search_fields = ("name", "keywords", "location")
    prepopulated_fields = {"slug": ("name",)}
    inlines = [PlaceImageInline, KeywordInline]


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)


@admin.register(ScanHistory)
class ScanHistoryAdmin(admin.ModelAdmin):
    list_display = ("landmark", "confidence", "scanned_at")


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "category", "is_published", "created_at")
    list_filter = ("category", "is_published", "created_at")
    search_fields = ("title", "content", "author")
    prepopulated_fields = {"slug": ("title",)}


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ("name", "blog_post", "is_approved", "created_at")
    list_filter = ("is_approved", "created_at")
    search_fields = ("name", "email", "message")
    actions = ["approve_comments"]

    def approve_comments(self, request, queryset):
        queryset.update(is_approved=True)
    approve_comments.short_description = "Approve selected comments"


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "is_read", "created_at")
    list_filter = ("is_read", "created_at")
    search_fields = ("name", "email", "subject", "message")


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ("question", "order", "is_published", "created_at")
    list_filter = ("is_published",)
    search_fields = ("question", "answer")
    list_editable = ("order", "is_published")
    ordering = ("order", "created_at")
