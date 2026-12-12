from django.contrib import admin
from django.shortcuts import redirect, render
from .models import *

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)

admin.site.register(tag)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'category', 'is_active')
    list_filter = ('category', 'is_active')
    search_fields = ('name', 'description')

    fieldsets = (
        ('Información del Producto', {
            'fields': ('name', 'description', 'price', 'category', 'is_active', 'image', 'tag')
        }),
    )

    ordering = ('-created_at',)
    filter_horizontal = ('tag',)

    def makeinactive(self, request, queryset):
        queryset.update(is_active=False)
    makeinactive.short_description = "Marcar productos como inactivos"

    def make_active(self, request, queryset):
        queryset.update(is_active=True)

        self.message_user(request, "productos activados correctamente")
    make_active.short_description = "Marcar productos como activos"

    def set_price(self, request, queryset):
        if 'apply' in request.POST:
            price = request.POST.get('price')
            queryset.update(price=price)
            self.message_user(request, "Precio actualizado correctamente")
            return redirect(request.get_full_path())
        return render(request, 'admin/set_price.html', context={'products': queryset})
    
    actions = [makeinactive, make_active, set_price]

class cartItemInline(admin.TabularInline):
    model = CartItem
    extra = 0

@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ('id', 'total_items', 'total_price')
    inlines = [cartItemInline]