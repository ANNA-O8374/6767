from django.shortcuts import render

# Create your views here.
def main(request):
    return render(request, 'main.html')

def bloglist(request):
    return render(request,'bloglist.html')