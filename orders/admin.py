from django.contrib import admin
from .models import Order


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'customer',
        'item',
        'quantity',
        'total_price',
        'status',
        'created_at',
    )

    list_filter = ('status', 'created_at')

    search_fields = (
        'customer__username',
        'item__name',
    )

    list_editable = ('status',)