from django.urls import path
from . import views

urlpatterns = [
    path('subscribe/', views.subscribe, name='subscribe'),
    path('subscriptions/', views.list_subscriptions, name='list_subscriptions'),
    path('cancel/', views.cancel_subscription, name='cancel_subscription'),
    path('exchange-rate/', views.exchange_rate, name='exchange_rate'),
    path('all/', views.all_subscriptions, name='all_subscriptions'),  # Add this
]
