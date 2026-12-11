import json
from collections import Counter
from datetime import timedelta

from django.contrib import messages
from django.contrib.auth import logout
from django.contrib.auth.decorators import user_passes_test
from django.contrib.auth.models import User
from django.http import HttpResponseNotAllowed
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from .models import FAQ, Landmark, Comment, ContactMessage, BlogPost, ScanHistory


def is_staff_user(user):
    return user.is_authenticated and user.is_staff


def dashboard_login(request):
    return redirect('login')


def dashboard_logout(request):
    logout(request)
    return redirect('login')


@user_passes_test(is_staff_user, login_url='login')
def dashboard_home(request):
    landmark_count = Landmark.objects.count()
    comment_count = Comment.objects.count()
    user_count = User.objects.count()
    faq_count = FAQ.objects.count()
    blog_count = BlogPost.objects.count()
    scan_count = ScanHistory.objects.count()
    contact_message_count = ContactMessage.objects.count()
    unread_contact_message_count = ContactMessage.objects.filter(is_read=False).count()
    read_contact_message_count = contact_message_count - unread_contact_message_count

    faq_answered_count = FAQ.objects.exclude(answer='').count()
    faq_unanswered_count = faq_count - faq_answered_count

    comment_approved_count = Comment.objects.filter(is_approved=True).count()
    comment_pending_count = comment_count - comment_approved_count

    # ── Landmark-et sipas kategorisë (për grafikun donut/bar) ──────────────
    category_counts = Counter(
        Landmark.objects.values_list('category', flat=True)
    )
    sorted_categories = sorted(category_counts.items(), key=lambda kv: kv[1], reverse=True)
    landmark_categories_labels = [c or 'Pa kategori' for c, _ in sorted_categories]
    landmark_categories_data = [n for _, n in sorted_categories]

    # ── Rritja e përdoruesve — të regjistruar për ditë, 14 ditët e fundit ──
    today = timezone.localdate()
    days_window = 14
    date_range = [today - timedelta(days=i) for i in range(days_window - 1, -1, -1)]
    users_by_day = Counter(
        timezone.localtime(dt).date()
        for dt in User.objects.values_list('date_joined', flat=True)
        if dt and dt.date() >= date_range[0]
    )
    users_growth_labels = [d.strftime('%d %b') for d in date_range]
    users_growth_daily = [users_by_day.get(d, 0) for d in date_range]
    users_before_window = User.objects.filter(date_joined__date__lt=date_range[0]).count()
    users_growth_cumulative = []
    running_total = users_before_window
    for count_today in users_growth_daily:
        running_total += count_today
        users_growth_cumulative.append(running_total)

    # ── Përmbledhje e përgjithshme e përmbajtjes (bar chart krahasues) ─────
    content_summary_labels = ['Landmarks', 'Blog', 'Komente', 'FAQ', 'Mesazhe', 'Skanime']
    content_summary_data = [
        landmark_count, blog_count, comment_count, faq_count,
        contact_message_count, scan_count,
    ]

    analytics = {
        'landmark_categories': {
            'labels': landmark_categories_labels,
            'series': landmark_categories_data,
        },
        'users_growth': {
            'labels': users_growth_labels,
            'series': users_growth_cumulative,
        },
        'content_summary': {
            'labels': content_summary_labels,
            'series': content_summary_data,
        },
        'contact_status': {
            'labels': ['Lexuar', 'Palexuar'],
            'series': [read_contact_message_count, unread_contact_message_count],
        },
        'faq_status': {
            'labels': ['Përgjigjur', 'Pa përgjigje'],
            'series': [faq_answered_count, faq_unanswered_count],
        },
        'comment_status': {
            'labels': ['Aprovuar', 'Në pritje'],
            'series': [comment_approved_count, comment_pending_count],
        },
    }

    return render(request, 'dashboard/dashboard.html', {
        'landmark_count': landmark_count,
        'comment_count': comment_count,
        'user_count': user_count,
        'faq_count': faq_count,
        'blog_count': blog_count,
        'scan_count': scan_count,
        'contact_message_count': contact_message_count,
        'unread_contact_message_count': unread_contact_message_count,
        'analytics_json': json.dumps(analytics),
    })


@user_passes_test(is_staff_user, login_url='login')
def dashboard_landmarks(request):
    return render(request, 'dashboard/landmarks.html')


@user_passes_test(is_staff_user, login_url='login')
def dashboard_comments(request):
    return render(request, 'dashboard/comments.html')


@user_passes_test(is_staff_user, login_url='login')
def dashboard_blog_posts(request):
    return render(request, 'dashboard/blog_posts.html')


@user_passes_test(is_staff_user, login_url='login')
def dashboard_contact_messages(request):
    return render(request, 'dashboard/contact_messages.html')


@user_passes_test(is_staff_user, login_url='login')
def dashboard_users(request):
    users = User.objects.order_by('-last_login', 'username')
    return render(request, 'dashboard/users.html', {'users': users})


# ─── FAQ CRUD ────────────────────────────────────────────────────────────────

@user_passes_test(is_staff_user, login_url='login')
def dashboard_faqs(request):
    faqs = FAQ.objects.order_by('order', 'created_at')
    return render(request, 'dashboard/faqs.html', {'faqs': faqs})


@user_passes_test(is_staff_user, login_url='login')
def dashboard_faq_create(request):
    if request.method == 'POST':
        question = request.POST.get('question', '').strip()
        answer = request.POST.get('answer', '').strip()
        order_raw = request.POST.get('order', '0').strip()
        is_published = request.POST.get('is_published') == 'on'
        contact_email = request.POST.get('contact_email', '').strip()
        contact_phone = request.POST.get('contact_phone', '').strip()

        if not question or not answer:
            messages.error(request, 'Pyetja dhe përgjigja janë të detyrueshme.')
        else:
            try:
                order = int(order_raw)
            except ValueError:
                order = 0
            FAQ.objects.create(
                question=question,
                answer=answer,
                order=order,
                is_published=is_published,
                contact_email=contact_email if contact_email else None,
                contact_phone=contact_phone if contact_phone else None,
            )
            messages.success(request, 'FAQ u shtua me sukses.')
            return redirect('dashboard_faqs')

    return render(request, 'dashboard/faq_form.html', {'faq': None})


@user_passes_test(is_staff_user, login_url='login')
def dashboard_faq_edit(request, pk):
    faq = get_object_or_404(FAQ, pk=pk)

    if request.method == 'POST':
        question = request.POST.get('question', '').strip()
        answer = request.POST.get('answer', '').strip()
        order_raw = request.POST.get('order', '0').strip()
        is_published = request.POST.get('is_published') == 'on'
        contact_email = request.POST.get('contact_email', '').strip()
        contact_phone = request.POST.get('contact_phone', '').strip()

        if not question or not answer:
            messages.error(request, 'Pyetja dhe përgjigja janë të detyrueshme.')
        else:
            try:
                order = int(order_raw)
            except ValueError:
                order = faq.order
            faq.question = question
            faq.answer = answer
            faq.order = order
            faq.is_published = is_published
            faq.contact_email = contact_email if contact_email else None
            faq.contact_phone = contact_phone if contact_phone else None
            faq.save()
            messages.success(request, 'FAQ u ndryshua me sukses.')
            return redirect('dashboard_faqs')

    return render(request, 'dashboard/faq_form.html', {'faq': faq})


@user_passes_test(is_staff_user, login_url='login')
def dashboard_faq_delete(request, pk):
    faq = get_object_or_404(FAQ, pk=pk)
    if request.method == 'POST':
        faq.delete()
        messages.success(request, 'FAQ u fshi me sukses.')
        return redirect('dashboard_faqs')
    return render(request, 'dashboard/faq_confirm_delete.html', {'faq': faq})


@user_passes_test(is_staff_user, login_url='login')
def dashboard_faq_toggle(request, pk):
    """Toggle is_published me një klikim nga tabela — vetëm POST."""
    if request.method != 'POST':
        return HttpResponseNotAllowed(['POST'])
    faq = get_object_or_404(FAQ, pk=pk)
    faq.is_published = not faq.is_published
    faq.save()
    status = 'publikuar' if faq.is_published else 'fshehur'
    messages.success(request, f'FAQ u {status} me sukses.')
    return redirect('dashboard_faqs')
