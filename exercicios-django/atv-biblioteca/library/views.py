from django.shortcuts import render, redirect, get_object_or_404, get_list_or_404
from django.urls import reverse_lazy, reverse
from django.http import HttpResponseBadRequest
from django.contrib import messages
from django.views.generic import ListView, CreateView, UpdateView, DetailView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from .forms import BookForm, AuthorForm
from .models import Book, Author

class BookRegisterView(LoginRequiredMixin, CreateView):
    model = Book
    form_class = BookForm
    template_name = 'book/register_edit.html'

    def form_valid(self, form): 
        form.instance.registered_by = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse("library:view_author_detailed", kwargs={'pk': self.object.authors.first().id})
    
class BookEditView(LoginRequiredMixin, UpdateView):
    model = Book
    form_class = BookForm
    template_name = 'book/register_edit.html'

    def get_queryset(self):
        return Book.objects.filter(registered_by=self.request.user)

    # def get(self, request, *args, **kwargs):
    #     self.object = self.get_object()
    #     if request.user.id != self.object.registered_by_id:
    #         messages.error(request, "Você não tem autorização para alterar este livro.")
    #         return redirect('library:view_books')
    #     return super().get(request, *args, **kwargs)

    def get_success_url(self):
        return reverse("library:view_author_detailed", kwargs={'pk': self.object.authors.first().id})

class BooksView(LoginRequiredMixin, ListView):
    model = Book
    template_name = 'book/view.html'
    context_object_name = 'books'

    def get_queryset(self):
        return Book.objects.order_by("title")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['books_available'] = Book.objects.filter(available=True).count()
        return context

class BookDeleteView(LoginRequiredMixin, DeleteView):
    model = Book
    template_name = "book/delete.html"
    success_url = reverse_lazy("library:view_books")

    def get_queryset(self):
        return Book.objects.filter(registered_by=self.request.user)
    
    # def get(self, request, *args, **kwargs):
    #     self.object = self.get_object()
    #     if request.user.id != self.object.registered_by_id:
    #         messages.error(request, "Você não tem autorização para excluir este livro.")
    #         return redirect('library:view_books')
    #     return super().get(request, *args, **kwargs)

class AuthorDetailedView(LoginRequiredMixin, DetailView):
    model = Author
    template_name = "author/view_detailed.html"

class AuthorRegisterView(LoginRequiredMixin, CreateView):
    model = Author
    form_class = AuthorForm
    template_name = "author/register.html"

    def form_valid(self, form):
        self.object = form.save()
        return redirect('library:view_author_detailed', self.object.id)

