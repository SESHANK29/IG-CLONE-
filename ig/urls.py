from django.contrib import admin
from django.urls import path
from insta import views
from django.contrib.auth import views as auth_views
from django.conf import settings
from django.conf.urls.static import static
from django.urls import include

urlpatterns = [
    path('grappelli/', include('grappelli.urls')),  # Admin panel with better UI

    path('admin/', admin.site.urls),

    # Home
    path('', include('insta.urls')),  # <<< include your app urls
]
