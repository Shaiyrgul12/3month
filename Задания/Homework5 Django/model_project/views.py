from django.views.generic import ListView, CreateView
from django.urls import reverse_lazy
from django.db.models import Q
from django.shortcuts import render
from .models import Product

class ProductListView(ListView):
    model = Product
    template_name = 'index.html'
    context_object_name = 'products'
    paginate_by = 12

    def get_queryset(self):
        queryset = super().get_queryset()
        q = self.request.GET.get('q')
        if q:
            queryset = queryset.filter(
                Q(title__icontains=q) | Q(description__icontains=q)
            )
        return queryset

    def render_to_response(self, context, **response_kwargs):
        if self.request.headers.get('x-requested-with') == 'XMLHttpRequest':
            # AJAX-суроо болсо, жөн гана карточкаларды кайтарып бер
            return render(self.request, 'partials/_products.html', context)
        return super().render_to_response(context, **response_kwargs)


class ProductCreateView(CreateView):
    model = Product
    template_name = 'create_product.html'
    fields = ['title', 'description', 'price']
    success_url = reverse_lazy('product_list')

