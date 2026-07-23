from django.urls import path
from . import views

urlpatterns = [

    # Home
    path('', views.home, name='home'),

    # My Profile
    path('profile/', views.profile, name='profile'),

    # Like Post
    path('like/<int:post_id>/', views.like_post, name='like_post'),

    # Delete Post
    path('delete/<int:post_id>/', views.delete_post, name='delete_post'),

]