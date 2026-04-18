from django.urls import path
from .views import PostListCreateAPIView, PostDetailAPIView
# from .views import PostCreateApiView
urlpatterns = [
    path('posts/', PostListCreateAPIView.as_view()),
    path('posts/<int:pk>/', PostDetailAPIView.as_view()),
    # path('post/', PostCreateApiView.as_view())
]

# from django.urls import path, include
# from rest_framework.routers import DefaultRouter
# from .views import PostViewSetApiView
#
# router = DefaultRouter()
# router.register(r'posts', PostViewSetApiView)
#
# urlpatterns += [
#     path('', include(router.urls)),
# ]