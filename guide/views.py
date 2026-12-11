from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.utils.translation import gettext as _
from django.utils.http import url_has_allowed_host_and_scheme
from django.urls import reverse
from django.conf import settings
from .models import Landmark, PlaceImage, BlogPost, Comment, ContactMessage


def _get_filter_class(category):
    """Map a landmark category to a MixItUp filter CSS class."""
    cat = (category or '').lower()
    if any(k in cat for k in ['cafe', 'kafe', 'bar', 'kafteri', 'coffee']):
        return 'kafe'
    if any(k in cat for k in ['restorant', 'restaurant', 'food', 'ushqim']):
        return 'restorant'
    if any(k in cat for k in ['school', 'library', 'university', 'shkoll', 'bibliotek', 'universit', 'edukim', 'arsim']):
        return 'edukim'
    if any(k in cat for k in ['museum', 'cultural', 'kulture', 'teatr', 'theater', 'art', 'galeri', 'kinema']):
        return 'kulture'
    if any(k in cat for k in ['sport', 'stadium', 'gym', 'fushe', 'palest']):
        return 'sport'
    if any(k in cat for k in ['monument', 'bust', 'statue', 'memorial', 'pageze', 'varr']):
        return 'monument'
    return 'tjera'


def home(request):
    # 3 landmarks added most recently for "Latest listing"
    latest_landmarks = Landmark.objects.order_by('-created_at')[:3]
    # Next 3 for "Objektet e Reja" section
    latest_new = Landmark.objects.order_by('-created_at')[3:6]
    # Monument / historical landmarks for the "Monumentet e Gjilanit" section
    monument_landmarks = Landmark.objects.filter(
        category__iregex=r'(monument|bust|historical|historik|memorial|statue)'
    ).order_by('-created_at')[:4]
    if monument_landmarks.count() < 4:
        monument_landmarks = Landmark.objects.order_by('-created_at')[:4]
    # 3 newest published blog posts for the news section
    blog_posts = BlogPost.objects.filter(is_published=True).order_by('-created_at')[:3]
    # Gallery items for the home gallery section
    all_images = PlaceImage.objects.select_related('landmark').all()[:9]
    gallery_items = [
        {'image': img, 'filter_class': _get_filter_class(img.landmark.category), 'landmark': img.landmark}
        for img in all_images
    ]

    filter_labels = {
        'kafe': 'Kafeteri',
        'restorant': 'Restorante',
        'edukim': 'Edukim',
        'kulture': 'Kulturë',
        'sport': 'Sport',
        'monument': 'Monumente',
        'tjera': 'Të Tjera',
    }
    used_classes = {item['filter_class'] for item in gallery_items}
    available_filters = [
        {'class': cls, 'label': filter_labels.get(cls, cls.title())}
        for cls in filter_labels
        if cls in used_classes
    ]

    return render(request, 'home.html', {
        'latest_landmarks': latest_landmarks,
        'latest_new': latest_new,
        'monument_landmarks': monument_landmarks,
        'blog_posts': blog_posts,
        'gallery_items': gallery_items,
        'available_filters': available_filters,
    })


def page(request, template_name):
    return render(request, template_name)


def about(request):
    # Monument landmarks for the "Monumentet e Gjilanit" section (same rule as homepage: always 4)
    monument_landmarks = Landmark.objects.filter(
        category__iregex=r'(monument|bust|historical|historik|memorial|statue)'
    ).order_by('-created_at')[:4]
    if monument_landmarks.count() < 4:
        monument_landmarks = Landmark.objects.order_by('-created_at')[:4]

    return render(request, 'about.html', {
        'monument_landmarks': monument_landmarks,
    })


def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        subject = request.POST.get('subject', '').strip()
        message = request.POST.get('message', '').strip()

        if name and email and message:
            ContactMessage.objects.create(
                name=name, email=email, subject=subject, message=message
            )
            messages.success(request, 'Faleminderit! Mesazhi juaj u dërgua me sukses.')
            return redirect('contact')
        else:
            messages.error(request, 'Ju lutem plotësoni emrin, email-in dhe mesazhin.')

    return render(request, 'contact.html')


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard_home' if request.user.is_staff else 'home')

    error = None
    next_url = request.POST.get('next') or request.GET.get('next') or ''

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            if next_url and url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}, require_https=request.is_secure()):
                return redirect(next_url)
            return redirect('home')
        error = 'Kredencialet nuk janë të sakta. Provoni përsëri.'

    return render(request, 'login.html', {'error': error, 'next': next_url})


def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    error = None
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')
        password2 = request.POST.get('password2', '')

        if not username or not email or not password or not password2:
            error = 'Ju lutem plotësoni të gjitha fushat.'
        elif password != password2:
            error = 'Fjalëkalimet nuk përputhen.'
        elif User.objects.filter(username=username).exists():
            error = 'Ky emër përdoruesi tashmë ekziston.'
        else:
            user = User.objects.create_user(username=username, email=email, password=password)
            login(request, user)
            return redirect('home')

    return render(request, 'register.html', {'error': error})


def logout_view(request):
    logout(request)
    return redirect('login')


def directions(request):
    return render(request, 'directions.html')


def gallery(request):
    # Fetch all PlaceImage objects and annotate with filter class
    all_images = PlaceImage.objects.select_related('landmark').all()
    gallery_items = []
    for img in all_images:
        gallery_items.append({
            'image': img,
            'filter_class': _get_filter_class(img.landmark.category),
            'landmark': img.landmark,
        })

    # Monument landmarks for the "Monumentet e Gjilanit" section
    monument_landmarks = Landmark.objects.filter(
        category__iregex=r'(monument|bust|historical|historik|memorial|statue)'
    ).order_by('-created_at')[:4]
    if monument_landmarks.count() < 4:
        monument_landmarks = list(monument_landmarks) + list(
            Landmark.objects.exclude(
                category__iregex=r'(monument|bust|historical|historik|memorial|statue)'
            ).order_by('-created_at')[:max(0, 4 - monument_landmarks.count())]
        )

    # Only show a filter button for a category if at least one photo in the
    # gallery actually belongs to it (so e.g. "Restorante" won't show up if
    # no restaurant has been added in the dashboard yet).
    filter_labels = {
        'kafe': 'Kafeteri',
        'restorant': 'Restorante',
        'edukim': 'Edukim',
        'kulture': 'Kulturë',
        'sport': 'Sport',
        'monument': 'Monumente',
        'tjera': 'Të Tjera',
    }
    used_classes = {item['filter_class'] for item in gallery_items}
    available_filters = [
        {'class': cls, 'label': filter_labels.get(cls, cls.title())}
        for cls in filter_labels
        if cls in used_classes
    ]

    return render(request, 'gallery.html', {
        'gallery_items': gallery_items,
        'monument_landmarks': monument_landmarks,
        'available_filters': available_filters,
    })


def page_404(request):
    return render(request, "404.html")


def facebook(request):
    return render(request, "facebook.html")


def instagram(request):
    return render(request, "instagram.html")


def linkedin(request):
    return render(request, "linkedin.html")


def property_view(request):
    landmarks = Landmark.objects.order_by('-created_at')
    return render(request, 'property.html', {'landmarks': landmarks})


def property_detail(request, pk):
    landmark = get_object_or_404(Landmark, pk=pk)
    return render(request, 'property-details.html', {'landmark': landmark})


def landmark_detail(request, slug):
    """Full detail page for a single landmark: photo, gallery, description,
    and a Google Maps embed. This is the page the home page's photo/camera
    recognition result links to ('View full details')."""
    landmark = get_object_or_404(Landmark, slug=slug)
    gallery_images = landmark.gallery.all()
    return render(request, 'landmark-detail.html', {
        'landmark': landmark,
        'gallery_images': gallery_images,
    })


def blog(request):
    """Blog listing page showing all published blog posts."""
    posts_qs = BlogPost.objects.filter(is_published=True).order_by('-created_at')

    category = request.GET.get('category', '')
    if category:
        posts_qs = posts_qs.filter(category__iexact=category)

    search_query = request.GET.get('search', '')
    if search_query:
        posts_qs = posts_qs.filter(
            title__icontains=search_query
        ) | posts_qs.filter(
            content__icontains=search_query
        ) | posts_qs.filter(
            excerpt__icontains=search_query
        )

    # Distinct categories actually used by published posts, with a post count each,
    # so the sidebar only ever shows categories that really exist in the database.
    all_published = BlogPost.objects.filter(is_published=True).exclude(category='')
    category_counts = {}
    for p in all_published:
        category_counts[p.category] = category_counts.get(p.category, 0) + 1
    categories = sorted(category_counts.items())

    recent_posts = BlogPost.objects.filter(is_published=True).order_by('-created_at')[:4]

    paginator = Paginator(posts_qs, 6)
    page_number = request.GET.get('page')
    posts = paginator.get_page(page_number)

    return render(request, 'blog.html', {
        'posts': posts,
        'categories': categories,
        'recent_posts': recent_posts,
        'active_category': category,
        'search_query': search_query,
    })


def blog_post_detail(request, slug):
    """Individual blog post page with comments. Anyone can read; only
    logged-in users can post a comment."""
    post = get_object_or_404(BlogPost, slug=slug, is_published=True)
    comments = post.comments.filter(is_approved=True)

    if request.method == 'POST':
        if not request.user.is_authenticated:
            return redirect(f"{reverse('login')}?next={request.path}")

        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        if name and email and message:
            Comment.objects.create(
                blog_post=post,
                name=name,
                email=email,
                message=message
            )
            messages.success(request, 'Komenti juaj u dërgua dhe pret aprovimin.')
            return redirect('blog_post_detail', slug=post.slug)
        else:
            messages.error(request, 'Ju lutem plotësoni të gjitha fushat.')

    all_published = BlogPost.objects.filter(is_published=True).exclude(category='')
    category_counts = {}
    for p in all_published:
        category_counts[p.category] = category_counts.get(p.category, 0) + 1
    categories = sorted(category_counts.items())

    return render(request, 'blog-post.html', {
        'post': post,
        'comments': comments,
        'categories': categories,
    })


def search_landmarks(request):
    """Search landmarks by location, category, or keywords."""
    query = request.GET.get('q', '')
    location = request.GET.get('location', '')
    category = request.GET.get('category', '')

    landmarks = Landmark.objects.all()

    if query:
        landmarks = landmarks.filter(
            name__icontains=query
        ) | landmarks.filter(
            keywords__icontains=query
        ) | landmarks.filter(
            description__icontains=query
        )

    if location:
        landmarks = landmarks.filter(location__icontains=location)

    if category:
        landmarks = landmarks.filter(category__icontains=category)

    landmarks = landmarks.order_by('-created_at')

    if landmarks.count() == 1:
        return redirect('landmark_detail', slug=landmarks.first().slug)

    return render(request, 'property.html', {'landmarks': landmarks, 'query': query})


def blog_post_redirect(request):
    """Redirect old /blog-post/ URL to the sample blog post."""
    try:
        first_post = BlogPost.objects.filter(is_published=True).order_by('-created_at').first()
        if first_post:
            return redirect('blog_post_detail', slug=first_post.slug)
    except Exception:
        pass
    return redirect('blog')


def set_language(request):
    """Language switcher view — compatible with Django 4.x."""
    from django.utils.translation import activate, LANGUAGE_SESSION_KEY
    from django.http import HttpResponseRedirect

    lang_code = request.POST.get('language', request.GET.get('language'))
    if lang_code and lang_code in dict(settings.LANGUAGES).keys():
        activate(lang_code)
        if hasattr(request, 'session'):
            request.session[LANGUAGE_SESSION_KEY] = lang_code

    next_url = request.POST.get('next', request.GET.get('next', '/'))
    response = HttpResponseRedirect(next_url)
    # Also set the cookie so the middleware picks it up
    response.set_cookie(
        settings.LANGUAGE_COOKIE_NAME,
        lang_code or 'sq',
        max_age=settings.LANGUAGE_COOKIE_AGE if hasattr(settings, 'LANGUAGE_COOKIE_AGE') else 60 * 60 * 24 * 365,
    )
    return response


def faq_view(request):
    """Faqja publike e pyetjeve të shpeshta — shfaq FAQs të publikuara,
    plus (nëse je i kyçur) pyetjet e tua që ende presin përgjigje."""
    from .models import FAQ
    faqs = FAQ.objects.filter(is_published=True).order_by('order', 'created_at')

    my_pending = []
    if request.user.is_authenticated:
        my_pending = FAQ.objects.filter(
            submitted_by=request.user, is_published=False
        ).order_by('-created_at')

    return render(request, 'faq.html', {'faqs': faqs, 'my_pending': my_pending})


def faq_submit(request):
    """Vetëm përdoruesit e kyçur mund të dërgojnë një pyetje/paqartësi të re.
    Pyetja ruhet pa përgjigje dhe e pa-publikuar, derisa admini t'i përgjigjet
    dhe ta publikojë nga dashboard-i (/dashboard/faqs/)."""
    if request.method != 'POST':
        return redirect('faq')

    if not request.user.is_authenticated:
        return redirect(f"{reverse('login')}?next={reverse('faq')}")

    from .models import FAQ
    question = request.POST.get('question', '').strip()
    contact_email = request.POST.get('contact_email', '').strip()
    contact_phone = request.POST.get('contact_phone', '').strip()
    
    if question:
        FAQ.objects.create(
            question=question,
            answer='',
            submitted_by=request.user,
            contact_email=contact_email if contact_email else None,
            contact_phone=contact_phone if contact_phone else None,
            is_published=False,
        )
        messages.success(
            request,
            'Faleminderit! Pyetja juaj u dërgua dhe do t\'i përgjigjemi së shpejti.'
        )
    else:
        messages.error(request, 'Ju lutem shkruani pyetjen tuaj.')

    return redirect('faq')
