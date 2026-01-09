from django.shortcuts import render, get_object_or_404
from posts.models import Postagem

def index(request):
    posts = Postagem.objects.order_by('data_postagem')

    return render(request, 'posts/index.html', { "posts" : posts })

def post(request, post_id):
    post = get_object_or_404(Postagem, pk=post_id)

    return render(request, 'posts/post.html', { "post" : post})