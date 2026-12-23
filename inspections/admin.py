from django.contrib import admin
from .models import Inspection


@admin.register(Inspection)
class InspectionAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'item',
        'inspector',
        'status',
        'inspection_date',
    )

    list_filter = ('status', 'inspection_date')

    search_fields = (
        'item__name',
        'inspector__username',
        'inspection_notes',
    )

    list_editable = ('status',)