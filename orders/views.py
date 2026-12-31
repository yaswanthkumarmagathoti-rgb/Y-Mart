from django.shortcuts import render,redirect
from django.views import View
from cart.models import Cart,CartItem
from .models import Orders,OrderItems
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Sum

# Create your views here.

class OrdersView(View):
    def get(self,request,pk):
        pass
    def post(self,request,pk):
        try:
            cartobj = Cart.objects.get(cartno = pk)
        except Cart.DoesNotExist:
            messages.error(request,"Cart not found or Order already placed")
            return redirect('getcartitemsurl')
        cartitems_qs = CartItem.objects.filter(cart = cartobj)
        userobj = User.objects.get(id=1)
        orderobj = Orders.objects.create(user = userobj)
        for item in cartitems_qs:
            OrderItems.objects.create(orders = orderobj,product = item.product,quantity = item.quantity,amount = item.quantity*item.product.price)
            item.delete()
        cartobj.delete()
        return redirect('generatebillurl',orderobj.ordno)

def generatebill(request,pk):
    if request.method == 'GET':
        orderobj = Orders.objects.get(ordno = pk)
        orderitems_qs = OrderItems.objects.filter(orders = orderobj)
        total_sum = OrderItems.objects.filter(orders = pk).aggregate(Sum('amount'))['amount__sum']
        return render(request,'orders/bill.html',{'orderitems':orderitems_qs,'total_sum':total_sum})