from django.urls import path
from . import views

urlpatterns = [
    path('', views.pay_view, name='pay_view'),
    path('create/<int:product_id>/', views.create_payment, name='create_payment'),
    path('payments/execute/', views.execute_payment, name='execute_payment'),
]


