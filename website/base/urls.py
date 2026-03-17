from django.urls import path
from base import views

urlpatterns = [
    path('',views.home),
    path('category/<cname>/',views.post,name='post'),
]