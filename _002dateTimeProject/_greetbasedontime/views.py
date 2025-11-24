from django.shortcuts import render
from django.http import HttpResponse
import datetime

# Create your views here.
def greetBadtime(request):
    date=datetime.datetime.now()
    h=int(date.strftime('%H'))
    msg='<h1>Hello Guest Very '
    if h<12:
        msg-msg+'Good Morning!!'
    elif h<16:
        msg=msg+'Good AfterNoon!!'
    elif h<21:
        msg=msg+'Good Evening!!'
    else:
        msg=msg+'Good Night'
    msg=msg+'</h1><hr>'
    msg1='<h1> Now Server Time is :'+str(date)+'</h1'
    _resultantResponse=msg+msg1
    return HttpResponse(_resultantResponse)
                
    

