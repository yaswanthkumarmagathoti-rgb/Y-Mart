from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def display(request):
    return HttpResponse('hello world')

def greet(request):
    return HttpResponse('My Self Yaswanth Kumar Magathoti')


def namepage(request):
    http_resp = render(request,'first.html')
    return http_resp

def calc(request):
    if request.method == 'GET':
        return render(request,'calculator.html')

    if request.method == 'POST':
        print(request.POST)
        v1 = int(request.POST['t1'])
        v2 = int(request.POST['t2'])
        if 'addi' in request.POST:
            action = 'addition'
            res = v1+v2
        elif 'subtr' in  request.POST:
            action = 'substration'
            res = v1-v2
        elif 'multi' in request.POST:
            action = 'multipication'
            res = v1*v2
        else:
            action = 'division'
            res = v1/v2
        return render(request,'calculator.html',{'result':res,'action':action})

def mtable(request):
    if request.method == 'GET':
        return render(request,'mtable.html')

    if request.method == 'POST':
        print(request.POST)
        v1 = int(request.POST['t1'])
        output = []
        for i in range(1,11):
            output.append(str(v1)+' * '+str(i)+' = '+str(v1*i))
        return render(request,'mtable.html',{'result':output})
