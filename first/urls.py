from django.urls import path
from . import views

urlpatterns = [
    path('',views.display),
    path('hi/',views.greet),  
    path('first/',views.namepage),
    path('calculator/',views.calc),
    path('table/',views.mtable),
]