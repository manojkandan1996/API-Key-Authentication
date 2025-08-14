from django.urls import path
from . import views

urlpatterns = [
    path('me/', views.me, name='me'),
    path('create-key/', views.create_api_key, name='create_api_key'),
    path('editor/', views.editor_only, name='editor_only'),
]
