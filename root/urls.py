from pathlib import Path
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from django.views.generic import RedirectView
from app.views import (
    home, login_view, register_view, logout_view, profile_view, contact_submit,
    contacts_view, partners_view, apartment_reservation_request_view,
    apartment_reservation_confirm_view,
    password_reset_request_view, password_reset_confirm_view, password_reset_resend_view,
    apartment_detail_api, telegram_webhook,
)

urlpatterns = [
    path('telegram/webhook/', telegram_webhook, name='telegram_webhook'),
    path('', home, name='home'),
    path('contacts/', contacts_view, name='contacts'),
    path('partners/', partners_view, name='partners'),
    path('login/', login_view, name='login'),
    path('register/', register_view, name='register'),
    path('logout/', logout_view, name='logout'),
    path('profile/', profile_view, name='profile'),
    path('contact/submit/', contact_submit, name='contact_submit'),
    path('apartments/reserve/', apartment_reservation_request_view, name='apartment_reservation_request'),
    path('apartments/reserve/verify/', apartment_reservation_confirm_view, name='apartment_reservation_confirm'),
    path('api/apartments/<int:pk>/', apartment_detail_api, name='apartment_detail_api'),
    path('password-reset/', password_reset_request_view, name='password_reset_request'),
    path('password-reset/verify/', password_reset_confirm_view, name='password_reset_confirm'),
    path('password-reset/resend/', password_reset_resend_view, name='password_reset_resend'),
    path('accounts/password/reset/', password_reset_request_view, name='account_reset_password'),
    path('accounts/', include('allauth.urls')),
]
if settings.DJANGO_ADMIN_PATH == 'admin':
    urlpatterns.append(path('admin/', admin.site.urls))
else:
    urlpatterns.extend([
        path('admin/', RedirectView.as_view(pattern_name='home', permanent=False)),
        path(f'{settings.DJANGO_ADMIN_PATH}/', admin.site.urls),
    ])

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
