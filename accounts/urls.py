from django.urls import path
from . import views

urlpatterns = [

    # Authentication
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register_view, name='register'),

    # Profile
    path('edit-profile/', views.edit_profile, name='edit_profile'),

    # Search
    path('search/', views.search_users, name='search_users'),

    # User Profile
    path('user/<str:username>/', views.user_profile, name='user_profile'),

    # Follow / Unfollow
    path('follow/<str:username>/', views.follow_user, name='follow_user'),

]