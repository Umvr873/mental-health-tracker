from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),

    path('logs/add/', views.log_create, name='log_add'),
    path('logs/', views.log_list, name='history'),
    path('logs/<int:pk>/edit/', views.log_edit, name='log_edit'),
    path('logs/<int:pk>/delete/', views.log_delete, name='log_delete'),

    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='tracker/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]
