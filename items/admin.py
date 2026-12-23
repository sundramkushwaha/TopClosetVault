from django.contrib import admin
from .models import Item


@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'category',
        'price',
        'stock',
        'is_available',
        'created_at',
    )

    list_filter = ('category', 'is_available')

    search_fields = ('name', 'description')

    list_editable = ('price', 'stock', 'is_available')