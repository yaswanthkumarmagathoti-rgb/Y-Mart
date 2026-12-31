from django.urls import path
from . import views



urlpatterns = [
    path('add-cart/<int:pk>/',views.CartView.as_view(),name='addtocarturl'),
    path('getcartitems/',views.CartView.as_view(),name='getcartitemsurl'),
    path('deletecartitem/<int:pk>/',views.ModifyCart.as_view(),name='deletecartitesmurl')
]