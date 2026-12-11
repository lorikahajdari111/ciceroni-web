from django.db import models
from django.conf import settings
from django.utils.text import slugify


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Landmark(models.Model):

    name = models.CharField(max_length=200)

    slug = models.SlugField(
        max_length=220,
        unique=True,
        blank=True
    )

    category = models.CharField(max_length=150)

    description = models.TextField()

    description_short = models.CharField(
        max_length=500,
        blank=True
    )

    purpose = models.TextField(blank=True)

    history = models.TextField(blank=True)

    year = models.CharField(
        max_length=120,
        blank=True
    )

    importance = models.CharField(
        max_length=500,
        blank=True
    )

    location = models.CharField(max_length=500)

    hours = models.CharField(
        max_length=500,
        blank=True
    )

    search_query = models.CharField(
        max_length=500,
        blank=True
    )

    keywords = models.CharField(
        max_length=1000,
        blank=True
    )

    photo = models.ImageField(
        upload_to="landmarks/",
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):

        if not self.slug:

            base_slug = slugify(self.name)

            slug = base_slug

            counter = 1

            while Landmark.objects.filter(slug=slug).exclude(pk=self.pk).exists():

                counter += 1

                slug = f"{base_slug}-{counter}"

            self.slug = slug

        super().save(*args, **kwargs)

    @property
    def keyword_list(self):
        return [
            k.strip()
            for k in self.keywords.split(",")
            if k.strip()
        ]


class PlaceImage(models.Model):

    landmark = models.ForeignKey(
        Landmark,
        on_delete=models.CASCADE,
        related_name="gallery"
    )

    image = models.ImageField(
        upload_to="landmarks/gallery/"
    )

    def __str__(self):
        return f"{self.landmark.name} Image"


class Keyword(models.Model):

    landmark = models.ForeignKey(
        Landmark,
        on_delete=models.CASCADE,
        related_name="keyword_objects"
    )

    word = models.CharField(max_length=100)

    def __str__(self):
        return self.word


class ScanHistory(models.Model):

    landmark = models.ForeignKey(
        Landmark,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    uploaded_image = models.ImageField(
        upload_to="scans/"
    )

    confidence = models.FloatField(default=0)

    scanned_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):

        if self.landmark:
            return f"{self.landmark.name} ({self.confidence}%)"

        return "Unknown Scan"


class BlogPost(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    content = models.TextField()
    excerpt = models.CharField(max_length=500, blank=True)
    author = models.CharField(max_length=100, default="Admin")
    category = models.CharField(max_length=100, blank=True)
    image = models.ImageField(upload_to="blog/", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title)
            slug = base_slug
            counter = 1
            while BlogPost.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                counter += 1
                slug = f"{base_slug}-{counter}"
            self.slug = slug
        super().save(*args, **kwargs)


class Comment(models.Model):
    blog_post = models.ForeignKey(BlogPost, on_delete=models.CASCADE, related_name="comments")
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_approved = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} - {self.blog_post.title}"


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} <{self.email}> - {self.subject or 'No subject'}"

class FAQ(models.Model):
    """Pyetjet e Shpeshta — menaxhohen nga admini dhe shfaqen në faqen /faq/.
    Mund të krijohen edhe nga vizitorë të kyçur (submitted_by), duke pruar
    përgjigjen dhe publikimin nga admini te dashboard-i."""

    question = models.CharField(
        max_length=500,
        verbose_name="Pyetja",
    )
    answer = models.TextField(
        blank=True,
        default='',
        verbose_name="Përgjigja",
    )
    submitted_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='submitted_faqs',
        verbose_name="Dërguar nga",
    )
    contact_email = models.EmailField(
        blank=True,
        null=True,
        verbose_name="Email për kontakt",
        help_text="Email i përdoruesit për të dërguar përgjigjen (opsionale)",
    )
    contact_phone = models.CharField(
        max_length=20,
        blank=True,
        null=True,
        verbose_name="Numër telefoni për kontakt",
        help_text="Numër telefoni për të dërguar përgjigjen (opsionale)",
    )
    order = models.PositiveIntegerField(
        default=0,
        verbose_name="Rendi i shfaqjes",
        help_text="Numri më i vogël shfaqet i pari.",
    )
    is_published = models.BooleanField(
        default=True,
        verbose_name="Publikuar",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["order", "created_at"]
        verbose_name = "FAQ"
        verbose_name_plural = "FAQs"

    @property
    def is_answered(self):
        return bool(self.answer.strip())

    def __str__(self):
        return self.question
