from django.shortcuts import render
from django.http import HttpResponse
from .models import Product

# Create your views here.
def getproducts(request):
    if request.method == 'GET':
        prd_qs = Product.objects.all()
        return render(request,'product/home.html',{'products':prd_qs})


def getproductdetails(request,pk):
    if request.method == 'GET':
        prd = Product.objects.get(prdno=pk)
        return render(request,'product/details.html',{'product':prd})