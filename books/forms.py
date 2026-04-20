from django import forms
from .models import Book

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author', 'genre', 'status', 'rating', 'description', 'notes', 'cover_image']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'e.g. Clean Code'}),
            'author': forms.TextInput(attrs={'placeholder': 'e.g. Robert C. Martin'}),
            'description': forms.Textarea(attrs={'rows': 3}),
            'notes': forms.Textarea(attrs={'rows': 3}),
            'rating': forms.NumberInput(attrs={'min': 0, 'max': 5}),
        }