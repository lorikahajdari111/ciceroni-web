from django.urls import path
from django.views.generic import RedirectView
from . import views, dashboard_views

urlpatterns = [

    # HOME
    path('', views.home, name='home'),

    # DASHBOARD
    path('dashboard/login/', dashboard_views.dashboard_login, name='dashboard_login'),
    path('dashboard/logout/', dashboard_views.dashboard_logout, name='dashboard_logout'),
    path('dashboard/', dashboard_views.dashboard_home, name='dashboard_home'),
    path('dashboard/landmarks/', dashboard_views.dashboard_landmarks, name='dashboard_landmarks'),
    path('dashboard/comments/', dashboard_views.dashboard_comments, name='dashboard_comments'),
    path('dashboard/blog-posts/', dashboard_views.dashboard_blog_posts, name='dashboard_blog_posts'),
    path('dashboard/contact-messages/', dashboard_views.dashboard_contact_messages, name='dashboard_contact_messages'),
    path('dashboard/users/', dashboard_views.dashboard_users, name='dashboard_users'),

    # DASHBOARD FAQ
    path('dashboard/faqs/', dashboard_views.dashboard_faqs, name='dashboard_faqs'),
    path('dashboard/faqs/create/', dashboard_views.dashboard_faq_create, name='dashboard_faq_create'),
    path('dashboard/faqs/<int:pk>/edit/', dashboard_views.dashboard_faq_edit, name='dashboard_faq_edit'),
    path('dashboard/faqs/<int:pk>/delete/', dashboard_views.dashboard_faq_delete, name='dashboard_faq_delete'),
    path('dashboard/faqs/<int:pk>/toggle/', dashboard_views.dashboard_faq_toggle, name='dashboard_faq_toggle'),

    # MAIN PAGES
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('directions/', views.directions, name='directions'),

    # PROPERTY
    path('property/', views.property_view, name='property'),
    path('property/<int:pk>/', views.property_detail, name='property_details'),

    # OBJEKTI (rezultati i njohjes me foto -> faqja e detajeve)
    path('objekti/<slug:slug>/', views.landmark_detail, name='landmark_detail'),

    # SEARCH
    path('search/', views.search_landmarks, name='search_landmarks'),

    # LANGUAGE
    path('set-language/', views.set_language, name='set_language'),

    # BLOG
    path('blog/', views.blog, name='blog'),
    path('blog/<slug:slug>/', views.blog_post_detail, name='blog_post_detail'),
    path('blog-post/', views.blog_post_redirect, name='blog_post'),

    # STATIC PAGES
    path('gallery/', views.gallery, name='gallery'),

    path('agent-profile/', views.page, {'template_name': 'agent_profile.html'}, name='agent_profile'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('faq/', views.faq_view, name='faq'),
    path('faq/submit/', views.faq_submit, name='faq_submit'),

    # HOME VARIANTS
    path('index/map/', views.page, {'template_name': 'index_map.html'}, name='index_map'),
    path('index/parallax/', views.page, {'template_name': 'index_parallax.html'}, name='index_parallax'),
    path('index/slider/', views.page, {'template_name': 'index_slideshow.html'}, name='index_slideshow'),
    path('index/video/', views.page, {'template_name': 'index_video.html'}, name='index_video'),

    # THANK YOU
    path('thank-you/', views.page, {'template_name': 'thank-you.html'}, name='thank_you'),

    # SOCIAL
    path('facebook/', views.facebook, name='facebook'),
    path('instagram/', views.instagram, name='instagram'),
    path('linkedin/', views.linkedin, name='linkedin'),
    path('google-plus/', RedirectView.as_view(pattern_name='home')),
    path('404/', views.page_404, name='404'),
    path("contact/", views.contact, name="contact"),
]
