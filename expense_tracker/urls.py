"""
URL configuration for expense_tracker project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from expenses.views import expense_list, add_expense, edit_expense, delete_expense, category_list, add_category, dashboard
from accounts.views import register_view, login_view, logout_view
from rest_framework.routers import DefaultRouter
from expenses.api_views import ExpenseViewSet, CategoryViewSet
from accounts.api_views import RegisterView, login_view

router = DefaultRouter()
router.register(r'expenses', ExpenseViewSet, basename='expense')
router.register(r'categories', CategoryViewSet, basename='category')

urlpatterns = [
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),

    path('expenses/', expense_list, name='expense_list'),
    path('expenses/add/', add_expense, name='add_expense'),
    path('expenses/edit/<int:id>/', edit_expense, name='edit_expense'),
    path('expenses/delete/<int:id>/', delete_expense, name='delete_expense'),

    path('categories/', category_list, name='category_list'),
    path('categories/add/', add_category, name='add_category'),
    path('dashboard/', dashboard, name='dashboard'),
    
    path('api/', include(router.urls)),
    path('api/register/', RegisterView.as_view()),
    path('api/login/', login_view),
]

