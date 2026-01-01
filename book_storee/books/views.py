from django.shortcuts import render, get_object_or_404, redirect
from.models import Book
# from authors.models import Author
from .forms import BookForm
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required

# Create your views here.

def home(request):
    return render(request, 'books/home.html')


@login_required
@staff_member_required
def add_book(request):
    
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('book_list')
    else:
        form = BookForm()

    return render(request, 'books/add-book.html', { 
        'form': form,
        'title': 'Add New Book'
        })


@login_required
def book_list(request):
    books = Book.objects.all()
    return render(request, 'books/book-list.html', {
        'books': books,
        'title': 'All Books'
        })


@login_required
def book_detail(request, id):
    book = get_object_or_404(Book, pk = id)
    return render(request, 'books/book-detail.html', {
        'book': book
    })


@login_required
@staff_member_required
def edit_book(request, id):
    existing_book = get_object_or_404(Book, pk = id)
    if request.method == 'POST':
        form = BookForm(request.POST, instance=existing_book)
        if form.is_valid():
            form.save()
            return redirect('book_list')
    else:
        form = BookForm(instance=existing_book)

    return render(request, 'books/edit-book.html', { 
        'form': form,
        'title': f'Upadate Book With id = {id}'
        })


@login_required
@staff_member_required
def delete_book(request, id):
    book = get_object_or_404(Book, pk = id)

    if request.method == 'POST':
        book.delete()
        return redirect('book_list')

    return render(request, 'books/delete-book.html', {
        'book': book,
        'title': f'Delete Book {book.title}'
    })
