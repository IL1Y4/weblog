from django.urls import path
from . import views

app_name = 'weblog'

urlpatterns = [
    path('', views.weblog, name='weblog'),
    path('<slug:slug>/', views.posts, name='posts'),
    path('comment/<int:post_id>/', views.add_comment, name='add_comment'),
]
