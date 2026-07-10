from django.shortcuts import render, redirect
from myapp.models import Book
# Create your views here.

def book_list(request):
    books = Book.objects.all()
    return render(
        request,
        "book_list.html",
        {"books": books}
    )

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