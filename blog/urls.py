from django.urls import path
from . import views

# urlpatterns = [
    # path('', views.PostListView.as_view(), name='post-list'),
    # path('post/<slug:slug>/', views.PostDetailView.as_view(), name='post-detail'),
    # path('post/new/', views.PostCreateView.as_view(), name='post-create'),
    # path('post/<slug:slug>/update/', views.PostUpdateView.as_view(), name='post-update'),
    # path('post/<slug:slug>/delete/', views.PostDeleteView.as_view(), name='post-delete'),
    # path('category/<str:category_name>/', views.CategoryPostListView.as_view(), name='category-posts'),
    # path('post/<slug:slug>/comment/', views.CommentCreateView.as_view(), name='comment-create'),
    # path('post/<slug:slug>/like/', views.LikePostView.as_view(), name='like-post'),


# ]

from django.urls import path
from . import views

urlpatterns = [
    # Authentication
    path('register/', views.RegisterView.as_view(), name='api-register'),
    path('login/', views.LoginView.as_view(), name='api-login'),
    
    # Posts
    path('posts/', views.PostListCreateView.as_view(), name='api-post-list'),
    path('posts/<slug:slug>/', views.PostDetailView.as_view(), name='api-post-detail'),
    path('my-posts/', views.UserPostsView.as_view(), name='api-user-posts'),
    
    # Categories
    path('categories/', views.CategoryListView.as_view(), name='api-category-list'),
    
    # Comments
    path('posts/<slug:slug>/comments/', views.CommentListCreateView.as_view(), name='api-comment-list'),
    
    # Likes
    path('posts/<slug:slug>/like/', views.LikePostView.as_view(), name='api-like-post'),
]