from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from .models import Book
from .forms import BookForm

# Home
def home(request):
    if request.user.is_authenticated:
        return redirect('shelf')
    return render(request, 'home.html')

# Register
def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('shelf')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})

# Login
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('shelf')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

# Logout
def logout_view(request):
    logout(request)
    return redirect('home')

# My Shelf
@login_required
def shelf(request):
    status_filter = request.GET.get('status', 'all')
    search = request.GET.get('search', '')

    books = Book.objects.filter(user=request.user)

    if status_filter != 'all':
        books = books.filter(status=status_filter)

    if search:
        books = books.filter(title__icontains=search) | \
                books.filter(author__icontains=search)

    total = Book.objects.filter(user=request.user)
    context = {
        'books': books,
        'status_filter': status_filter,
        'search': search,
        'total_finished': total.filter(status='finished').count(),
        'total_reading': total.filter(status='reading').count(),
        'total_want': total.filter(status='want').count(),
    }
    return render(request, 'shelf.html', context)

# Add Book
@login_required
def add_book(request):
    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES)
        if form.is_valid():
            book = form.save(commit=False)
            book.user = request.user
            book.save()
            return redirect('shelf')
    else:
        form = BookForm()
    return render(request, 'add_book.html', {'form': form})

# Book Detail
@login_required
def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk, user=request.user)
    return render(request, 'book_detail.html', {'book': book})

# Edit Book
@login_required
def edit_book(request, pk):
    book = get_object_or_404(Book, pk=pk, user=request.user)
    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES, instance=book)
        if form.is_valid():
            form.save()
            return redirect('book_detail', pk=pk)
    else:
        form = BookForm(instance=book)
    return render(request, 'add_book.html', {'form': form, 'edit': True})

# Delete Book
@login_required
def delete_book(request, pk):
    book = get_object_or_404(Book, pk=pk, user=request.user)
    if request.method == 'POST':
        book.delete()
        return redirect('shelf')
    return render(request, 'confirm_delete.html', {'book': book})

# Dashboard
@login_required
def dashboard(request):
    books = Book.objects.filter(user=request.user)
    
    # Books per month data for chart
    from django.db.models.functions import TruncMonth
    monthly = books.filter(status='finished')\
                   .annotate(month=TruncMonth('created_at'))\
                   .values('month')\
                   .annotate(count=Count('id'))\
                   .order_by('month')

    # Genre data for pie chart
    genres = books.values('genre').annotate(count=Count('id'))

    months = [str(m['month'].strftime('%b')) for m in monthly if m['month']]
    counts = [m['count'] for m in monthly]

    context = {
        'total_books': books.count(),
        'total_finished': books.filter(status='finished').count(),
        'total_reading': books.filter(status='reading').count(),
        'months': months,
        'counts': counts,
        'genres': list(genres),
    }
    return render(request, 'dashboard.html', context)