from django.shortcuts import render
from django.views import View


# Create your views here.

class AccountView(View):
    def get(self,request):
        return render(request,'account/account.html')
    def post(self,request):
        pass