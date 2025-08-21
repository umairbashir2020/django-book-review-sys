from django.shortcuts import render,redirect,get_object_or_404
from book.forms import BookForm
from book.models import Book
from book.genres import Genre
from django.contrib import messages
# Create your views here.
def home(request):    
    return render(request, 'book/home.html')

def book_create(request):
    if request.method == 'POST':
        form =BookForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,'Book created successfully!')
            return redirect('book_create')
    else:
        form = BookForm
    return render(request,'book/bookoperations/book_form.html',{'form':form})

def book_list(request):
    genre_filter = request.GET.get('genre')  # Get selected genre from URL
    if genre_filter:
        books = Book.objects.filter(genre__name=genre_filter)  # filter books by genre
    else:
        books = Book.objects.all()  # show all books if no filter

    genres = Genre.objects.all()  # for dropdown
    return render(request, "book/bookoperations/book_list.html", {
        "books": books,
        "genres": genres,
    })

def book_detail(request,pk):
    book_detail = Book.objects.get(pk=pk)
    return render(request,'book/bookoperations/book_detail.html',{'book':book_detail})


def book_update(request,pk):
    book = Book.objects.get(pk=pk)
    if request.method =="POST":
        form = BookForm(request.POST,instance=book)
        if form.is_valid():
            form.save()
            messages.success(request,'Book updated successfully!')
            return redirect('book_list')
    else:
        form =BookForm(instance=book)        
    return render(request,'book/bookoperations/book_form.html',{'form':form})

def book_delete(request,pk):
    # book = Book.objects.get(pk=pk)
    # book.delete()
    # messages.success(request,'Book has been deleted successfully!')
    # return redirect('book_list')

# OR 

    book = get_object_or_404(Book, pk=pk)
    if request.method =='POST':
        book.delete()
        messages.success(request, "Book has been deleted successfully!")
        return redirect("book_list")
     # Show confirmation page
    return render(request, "book/bookoperations/book_confirm_delete.html", {"book": book})