from django.contrib import admin
from .models import Category, Product, ProductImage

class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1
    classes = ['collapse']

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'product_type', 'price', 'available', 'is_featured', 'created_at']  # Añadido 'is_featured'
    list_filter = ['category', 'available', 'is_featured', 'product_type', 'created_at']  # Añadido 'is_featured'
    search_fields = ['name', 'description']
    list_editable = ['price', 'available', 'is_featured']  # Añadido 'is_featured'
    
    fieldsets = [
        ('Información Básica', {
            'fields': ['name', 'category', 'product_type', 'price']
        }),
        ('Estado y Destacado', {  # Nuevo fieldset
            'fields': ['available', 'is_featured'],
            'classes': ['wide']
        }),
        ('Descripción', {
            'fields': ['description'],
            'classes': ['wide']
        }),
        ('Imagen Principal', {
            'fields': ['image'],
            'classes': ['collapse']
        }),
        ('Metadata (Automático)', {  # Opcional: para campos automáticos
            'fields': ['slug'],
            'classes': ['collapse']
        }),
    ]
    
    inlines = [ProductImageInline]
    
    # Opcional: Acciones personalizadas para marcar/destacar productos
    actions = ['mark_as_featured', 'mark_as_not_featured']
    
    def mark_as_featured(self, request, queryset):
        updated = queryset.update(is_featured=True)
        self.message_user(request, f'{updated} productos marcados como destacados.')
    mark_as_featured.short_description = "Marcar productos seleccionados como destacados"
    
    def mark_as_not_featured(self, request, queryset):
        updated = queryset.update(is_featured=False)
        self.message_user(request, f'{updated} productos quitados de destacados.')
    mark_as_not_featured.short_description = "Quitar productos seleccionados de destacados"

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'product_count', 'featured_product_count', 'description_preview']  # Añadido 'featured_product_count'
    search_fields = ['name']
    
    def description_preview(self, obj):
        return obj.description[:50] + '...' if obj.description else 'Sin descripción'
    description_preview.short_description = 'Descripción'
    
    def product_count(self, obj):
        return obj.product_set.count()
    product_count.short_description = 'Total Productos'
    
    def featured_product_count(self, obj):
        return obj.product_set.filter(is_featured=True).count()
    featured_product_count.short_description = 'Productos Destacados'

@admin.register(ProductImage)
class ProductImageAdmin(admin.ModelAdmin):
    list_display = ['product', 'image_preview', 'product_is_featured']  # Añadido 'product_is_featured'
    list_filter = ['product__category', 'product__is_featured']  # Añadido filtro por destacado
    
    def image_preview(self, obj):
        if obj.image:
            return f'<img src="{obj.image.url}" style="width: 50px; height: 50px; object-fit: cover;" />'
        return "Sin imagen"
    image_preview.allow_tags = True
    image_preview.short_description = 'Vista Previa'
    
    def product_is_featured(self, obj):
        return obj.product.is_featured
    product_is_featured.boolean = True
    product_is_featured.short_description = '¿Destacado?'