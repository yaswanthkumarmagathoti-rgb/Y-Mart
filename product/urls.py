from django.urls import path
from . import views


urlpatterns = [
    path('home/',views.getproducts,name='homeurl'),
    path('details/<int:pk>/',views.getproductdetails,name='detailurl'),
]