from django.shortcuts import render

# Create your views here.
def hello(request):
    return render(request,'hello.html')

def welcome(request):
    return render(request,'welcome.html')

def about(request):
    return render(request,'about.html')

def link(request):
    return render(request,'hello.html')

def back(request):
    return render(request,'welcome.html')

def sum(request):
    return render(request,'sum.html')

def result(request):
    n1=int(request.POST['num1'])
    n2=int(request.POST['num2'])
    s=n1+n2
    # return render(request,'sum.html',{'S':s})
    return render(request,'result.html',{'S':s})

def calculator(request):
    result = ""

    if request.POST:
        n1 = int(request.POST['num1'])
        n2 = int(request.POST['num2'])
        opr = request.POST['opr']

        if opr == '+':
            result = n1 + n2
        elif opr == '-':
            result = n1 - n2
        elif opr == '*':
            result = n1 * n2
        elif opr == '/':
            result = n1 / n2

    return render(request,'calculator.html',{'result':result})

def factorial(request):

    result = ""

    if request.POST:

        n = int(request.POST['num'])

        fact = 1

        for i in range(1, n + 1):
            fact = fact * i

        result = fact

    return render(request, 'factorial.html', {'result': result})