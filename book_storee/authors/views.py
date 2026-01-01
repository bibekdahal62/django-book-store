from django.shortcuts import render, redirect
from .models import Author
from .forms import AuthorForm
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import login_required

# Create your views here.

@login_required
@staff_member_required
def add_author(request):
    
    if request.method =='POST':
        form = AuthorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('add_book')
    else:
        form = AuthorForm()
    return render(request, 'authors/add-author.html', {
        'form': form,
        'title': 'Add new Author'
    })


@login_required
def author_list(request):
    authors = Author.objects.all()
    return render(request, 'authors/author-list.html', {
        'authors': authors,
        'title': "All Authors"
    })