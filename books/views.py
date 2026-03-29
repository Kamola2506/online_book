from django.shortcuts import render, redirect, get_object_or_404
from .models import Book
from .forms import BookForm

def home(request):
    books = Book.objects.all()  # barcha kitoblarni ko'rsatish
    return render(request, 'home.html', {'books': books})

def add_book(request):
    if request.method == "POST":
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = BookForm()
    return render(request, 'add_book.html', {'form': form})

def book_list(request):
    books = Book.objects.all()
    return render(request, 'book_list.html', {'books': books})

def book_detail(request, id):
    book = get_object_or_404(Book, pk=id)
    if request.method == 'POST':  # bu POST bo'lishi kerak
        form = BookForm(request.POST, instance=book)  # mavjud kitobni tahrirlash
        if form.is_valid():
            form.save()
            return redirect('book_detail', id=book)
    else:
        form = BookForm(instance=book)
    return render(request, 'book_detail.html', {'form': form, 'book': book})

