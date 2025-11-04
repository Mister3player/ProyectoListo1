# products/views.py
from django.shortcuts import render 
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
# Asegúrate que el modelo ProductImage exista, si no, puedes eliminarlo de esta línea:
from .models import Product, Category, ProductImage 
from django.contrib.auth.mixins import LoginRequiredMixin

# ==============================================================================
# VIEWS EXISTENTES (MANTENIDAS)
# ==============================================================================

class ProductListView(ListView):
    model = Product
    template_name = 'products/list.html'
    context_object_name = 'products'
    
    def get_queryset(self):
        return Product.objects.filter(available=True)

class ProductDetailView(DetailView):
    model = Product
    template_name = 'products/detail.html'
    context_object_name = 'product'

class ProductCreateView(LoginRequiredMixin, CreateView):
    model = Product
    template_name = 'products/product_form.html'
    fields = ['name', 'description', 'price', 'category', 'image', 'available', 'product_type', 'is_featured']  # Añadido 'is_featured'
    success_url = reverse_lazy('products:product_list')
    
    def form_valid(self, form):
        # NOTA: Esto asume que tienes un campo 'created_by' o que el usuario está logueado
        # Si da un error, comenta o borra la siguiente línea:
        # form.instance.created_by = self.request.user
        return super().form_valid(form)

class ProductUpdateView(LoginRequiredMixin, UpdateView):
    model = Product
    template_name = 'products/product_form.html'
    fields = ['name', 'description', 'price', 'category', 'image', 'available', 'product_type', 'is_featured']  # Añadido 'is_featured'
    success_url = reverse_lazy('products:product_list')

class ProductDeleteView(LoginRequiredMixin, DeleteView):
    model = Product
    template_name = 'products/product_confirm_delete.html'
    success_url = reverse_lazy('products:product_list')

# ==============================================================================
# VIEWS FUNCIONALES PARA EL FRONT-END (ACTUALIZADAS)
# ==============================================================================

# VISTA PARA LA PÁGINA PRINCIPAL (home.html) - ACTUALIZADA
def home_view(request):
    # Obtener productos destacados y disponibles (máximo 6)
    featured_products = Product.objects.filter(
        is_featured=True, 
        available=True
    ).order_by('-created_at')[:6]
    
    # Si no hay productos destacados, mostrar los últimos disponibles como fallback
    if not featured_products:
        featured_products = Product.objects.filter(available=True).order_by('-created_at')[:3]
    
    contexto = {'featured_products': featured_products}
    
    return render(request, 'home.html', contexto)

# VISTA PARA EL MENÚ COMPLETO (menu.html) - Agrupación por Categoría
def menu_view(request):
    # Obtiene solo las categorías que tienen productos disponibles
    # y los precarga eficientemente (prefetch_related)
    categories = Category.objects.filter(
        product__available=True 
    ).distinct().prefetch_related(
        'product_set'
    ).order_by('name') 
    
    contexto = {'categories': categories}
    
    return render(request, 'menu.html', contexto)

# VISTA PARA PRODUCTOS DESTACADOS (opcional - si quieres una página separada)
def featured_products_view(request):
    """Vista para mostrar todos los productos destacados"""
    featured_products = Product.objects.filter(
        is_featured=True, 
        available=True
    ).order_by('-created_at')
    
    contexto = {
        'featured_products': featured_products,
        'title': 'Productos Destacados'
    }
    
    return render(request, 'products/featured_list.html', contexto)

# VISTAS SIMPLES PARA PÁGINAS ESTÁTICAS (Necesarias para que las URLs funcionen)
def about_view(request):
    return render(request, 'about.html')

def contact_view(request):
    return render(request, 'contact.html')

def services_view(request):
    return render(request, 'services.html')