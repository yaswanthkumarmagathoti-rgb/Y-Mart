from django.shortcuts import render,redirect
from django.views import View
from .models import Cart,CartItem
from product.models import Product
from django.contrib.auth.models import User

# Create your views here.
class CartView(View):
    def get(self,request):
        userobj = User.objects.get(id=1)
        cart_qs = Cart.objects.filter(user = userobj)
        if len(cart_qs) == 0:
            return render(request,'cart/cart.html',{'cartitems':None,'cartno':None})
        else:
            cartitems_qs = CartItem.objects.filter(cart = cart_qs[0])
            cartitems = []
            for item in cartitems_qs:
                item_details = {}
                item_details['cartno'] = item.cartitemno
                item_details['cart'] = item.cart
                item_details['product'] = item.product
                item_details['quantity'] = item.quantity
                item_details['amount'] = item.product.price * item.quantity
                cartitems.append(item_details)
            return render(request,'cart/cart.html',{'cartitems':cartitems,'cartno':cart_qs[0].cartno})
    def post(self,request,pk):
        qty = int(request.POST['qty'])
        userobj = User.objects.get(id=1)
        cart_qs = Cart.objects.filter(user = userobj)
        productobj = Product.objects.get(prdno = pk)
        if len(cart_qs) == 0:
            cart_obj = Cart.objects.create(user = userobj)
            CartItem.objects.create(cart = cart_obj,product = productobj,quantity = qty)
        else:
            CartItem.objects.create(cart = cart_qs[0],product = productobj,quantity = qty)
        return redirect('getcartitemsurl')


class ModifyCart(View):
    def get(self,request,pk):
        cartitemobj = CartItem.objects.get(cartitemno = pk)
        cartitemobj.delete()
        return redirect('getcartitemsurl')