from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [

    # Admin Panel
    path('admin/', admin.site.urls),

    # Posts App URLs
    path('', include('posts.urls')),

    # Accounts App URLs
    path('', include('accounts.urls')),

]

# Serve Media Files in Development
if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )