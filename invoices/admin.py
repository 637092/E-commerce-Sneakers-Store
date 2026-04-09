from django.contrib import admin
from .models import Invoice


@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = (
        'invoice_number',
        'user',
        'order',
        'amount',
        'created_at',
    )

    list_filter = ('created_at',)
    search_fields = ('invoice_number', 'user__username', 'order__id')

    readonly_fields = (
        'invoice_number',
        'user',
        'order',
        'amount',
        'created_at',
    )
def order_items(self, obj):
    return ", ".join(
        [f"{i.product.name} x {i.quantity}" for i in obj.order.items.all()]
    )

order_items.short_description = "Order Items"
