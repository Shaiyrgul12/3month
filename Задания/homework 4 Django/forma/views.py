# views.py
from django.shortcuts import render
from .forms import ContactForm

def contact_view(request):
    message = ''
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            message = f"Спасибо, {name}!"
            form = ContactForm()  
    else:
        form = ContactForm()
    return render(request, 'contact.html', {'form': form, 'message': message})


from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView
from .models import Post

class PostCreateView(CreateView):
    model = Post
    fields = ['title', 'content', 'author']
    template_name = 'post_form.html'
    success_url = reverse_lazy('post_list')

class PostListView(ListView):
    model = Post
    template_name = 'post_list.html'
    context_object_name = 'posts'


from django.views.generic import UpdateView

class PostUpdateView(UpdateView):
    model = Post
    fields = ['title', 'content', 'author']
    template_name = 'post_form.html'
    success_url = reverse_lazy('post_list')


