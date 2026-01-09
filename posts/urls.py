from django.urls import path
from posts.views import index, post

urlpatterns = [
    path('', index, name='index'),
    path('<int:post_id>', post, name='post')
]