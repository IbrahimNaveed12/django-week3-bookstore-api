from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from .forms import BookForm
from .models import Book


def home(request):
    return redirect('book_list')


class BookListView(ListView):
    model = Book
    template_name = 'books/book_list.html'
    context_object_name = 'books'

    def get_queryset(self):
        books = Book.objects.all().order_by('-created')
        q = self.request.GET.get('q')
        if q:
            books = books.filter(title__icontains=q)   # search by title
        return books


class BookDetailView(DetailView):
    model = Book
    template_name = 'books/book_detail.html'
    context_object_name = 'book'


class BookCreateView(LoginRequiredMixin, CreateView):
    model = Book
    form_class = BookForm
    template_name = 'books/book_form.html'
    success_url = reverse_lazy('book_list')
    extra_context = {'heading': 'Add Book'}


class BookUpdateView(LoginRequiredMixin, UpdateView):
    model = Book
    form_class = BookForm
    template_name = 'books/book_form.html'
    success_url = reverse_lazy('book_list')
    extra_context = {'heading': 'Edit Book'}


class BookDeleteView(LoginRequiredMixin, DeleteView):
    model = Book
    template_name = 'books/book_confirm_delete.html'
    success_url = reverse_lazy('book_list')
    context_object_name = 'book'


@login_required
def dashboard(request):
    total_books = Book.objects.count()
    low_stock = Book.objects.filter(stock__lt=5).order_by('stock')
    total_stock = sum(book.stock for book in Book.objects.all())
    context = {'total_books': total_books, 'total_stock': total_stock, 'low_stock': low_stock}
    return render(request, 'dashboard.html', context)
