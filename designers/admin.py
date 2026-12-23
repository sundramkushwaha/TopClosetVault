from django.contrib import admin
from .models import Designer


@admin.register(Designer)
class DesignerAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'email',
        'phone',
        'is_active',
        'created_at',
    )

    list_filter = ('is_active',)

    search_fields = ('name', 'email', 'phone')

    list_editable = ('is_active',)