from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    
    path('about/', views.about_view, name='about'),
    path('about/contacts/', views.contacts_view, name='contacts'),
    path('about/find-us/', views.find_us_view, name='find_us'),
    
    path('products/', views.products_view, name='products'),
    path('products/categories/', views.categories_view, name='categories'),
    path('products/all/', views.all_products_view, name='all_products'),
    
    path('cart/', views.cart_view, name='cart'),
    
    path('faq/', views.faq_view, name='faq'),
]