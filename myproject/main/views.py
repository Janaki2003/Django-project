from django.shortcuts import render

def index(request):
    return render(request, 'highfashion/index.html')
def about(request):
    return render(request, 'highfashion/about.html')
def blog(request):
    return render(request, 'highfashion/blog.html')
def collections(request):
    return render(request, 'highfashion/collections.html')
def locator(request):
    return render(request, 'highfashion/locator.html')

def home(request):
    if request.method == "POST":
        complaint = request.POST.get('complaint')
        category = request.POST.get('category')

        print(complaint, category)  # later AI logic here

    return render(request, 'index.html')