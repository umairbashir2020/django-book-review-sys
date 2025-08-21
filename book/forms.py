from django import forms
from book.models import Book

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = [
            'title','author','description','genre','isbn','publish_date'
        ]
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control','placeholder':'Enter book title'}),
            'author': forms.TextInput(attrs={'class': 'form-control','placeholder':'Enter Book Author Name'}),
            'isbn': forms.TextInput(attrs={'class': 'form-control','placeholder':'Enter ISBN Number'}),
            'genre': forms.Select(attrs={'class': 'form-select','placeholder':''}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3  ,'placeholder':'Enter your book description'}),
            'publish_date': forms.DateInput(
                attrs={'class': 'form-control', 'type': 'date'}
            ),
            'genre': forms.Select(attrs={'class': 'form-select'}),  # Dropdown
        }