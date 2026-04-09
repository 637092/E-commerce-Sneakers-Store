from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Invoice
from store.models import Order   # adjust app name
import uuid

@login_required
def create_invoice(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)

    invoice = Invoice.objects.create(
        user=request.user,
        order_id=order.id,
        amount=order.total_price,  # ✅ comes from DB
        invoice_number=f"INV-{uuid.uuid4().hex[:8].upper()}"
    )

    return render(request, 'invoice.html', {'invoice': invoice})
