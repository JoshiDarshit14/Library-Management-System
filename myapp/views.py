from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse, HttpResponseNotFound
from django.views.decorators.http import require_http_methods
@require_http_methods(["GET"])
def show(request):
    return HttpResponse('<h1>This is Http GET request.</h1>')

from django.shortcuts import render

#importing loading from django template
from django.template import loader
#creatre your views here
from django.http import HttpResponse
def index(request):
    template = loader.get_template('index.html') #getting our template
    name = {
        'student':'Rahul',
        'course':'Python',
        'city':'Rajkot',
        'marks': 75
    }

    
    return HttpResponse(template.render(name)) # rendering the template in Httpresponse

from django.http import HttpResponse

def home(request):
    return render(request, "home.html")


from .models import Book

def book_list(request):
    books = Book.objects.all()

    return render(
        request,
        "book.html",
        {"books": books}
    )


from django.shortcuts import render, redirect
from .models import Book

def add_book(request):

    if request.method == "POST":

        title = request.POST["title"]
        author = request.POST["author"]
        price = request.POST["price"]

        available = "available" in request.POST

        Book.objects.create(
            title=title,
            author=author,
            price=price,
            available=available
        )

        return redirect("/backend/")

    return render(request, "add_book.html")

def book_list(request):

    if request.method == "POST":
        selected_ids = request.POST.getlist("book_ids")

        Book.objects.filter(id__in=selected_ids).delete()

        return redirect("/backend/")

    books = Book.objects.all()

    return render(
        request,
        "book.html",
        {"books": books}
    )

def Edit_book(request, id):

    book = Book.objects.get(id=id)

    if request.method == "POST":

        book.title = request.POST["title"]
        book.author = request.POST["author"]
        book.price = request.POST["price"]
        book.available = "available" in request.POST
        
        book.save()

        return redirect("/backend/")

    return render(
        request,
        "Edit_book.html",
        {"book": book}
    )

        
from django.shortcuts import redirect
from .models import Book

def issue_book(request, id):
    book = Book.objects.get(id=id)
    book.available = False
    book.save()
    return redirect("/backend/")

def return_book(request, id):
    book = Book.objects.get(id=id)
    book.available = True
    book.save()
    return redirect("/backend/")

