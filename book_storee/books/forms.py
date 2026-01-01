from django import forms
from .models import Book, Author


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author', 'published_date', 'language', 'author']
        labels = {
            'title': 'Book Title',
            'author': 'Author Name',
            'published_date': 'Date Published',
            'language': 'Language',
        }

        author = forms.ModelChoiceField(
            queryset=Author.objects.all(),
            empty_label="Select Author"
        )

        widgets = {
            'published_date': forms.DateInput(
                attrs={'type': 'date'},
            )
        }


class AuthorForm(forms.ModelForm):
    class Meta:
        model = Author
        fields = ['name', 'email']
        labels = {
            'name': 'Author Name',
            'email': 'Author Email',
        }