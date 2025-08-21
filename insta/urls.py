from django.contrib import admin
from django.urls import path
from django.conf.urls.static import static
from django.conf import settings
from insta import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),  # use your own login_view
    path('logout/', views.logout_view, name='logout'),
    path('explore/', views.explore, name='explore'),  # Explore page
    path("profile/edit/", views.edit_profile, name="edit_profile"),
    path("profile/<str:username>/", views.view_profile, name="view_profile"),
    path("settings/", views.settings_view, name="settings"),
]

