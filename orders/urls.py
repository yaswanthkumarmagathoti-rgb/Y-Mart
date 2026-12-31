from django.urls import path
from . import views

urlpatterns = [
    path('createorder/<int:pk>/',views.OrdersView.as_view(),name='ordersviewurl'),
    path('generatebill/<int:pk>/',views.generatebill,name='generatebillurl'),
]
