from django.urls import path
from . import views

urlpatterns = [
    path('', views.starting_page, name="starting-page"),  # pyright: ignore[reportCallIssue, reportArgumentType]
    path('posts', views.posts, name="posts-page"),  # pyright: ignore[reportCallIssue, reportArgumentType]
    path('posts/<slug:slug>', views.post_detail, name="post-detail-page"),  # pyright: ignore[reportCallIssue, reportArgumentType]
]
