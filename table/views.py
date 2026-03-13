from django.shortcuts import render

# Create your views here.
def myData(request):
    d={'Name':'Smrutiranjan','Lastname':'Routray','Subject':'Python','Mode':'Offline'}
    return render(request,'myData.html',d)