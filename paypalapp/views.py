from django.shortcuts import render, redirect
from .models import Product, Payment
from .configure import paypalrestsdk
from django.http import JsonResponse, HttpResponse
import paypalrestsdk

def pay_view(request):
    products = Product.objects.all()
    return render(request, "paypalapp/pay.html", {"products": products})

def create_payment(request, product_id):
    product = Product.objects.get(id=product_id)

    payment = paypalrestsdk.Payment({
        "intent": "sale",
        "payer": {"payment_method": "paypal"},
        "redirect_urls": {
            "return_url": "http://localhost:8000/payments/execute/",
            "cancel_url": "http://localhost:8000/payments/cancel/"
        },
        "transactions": [{
            "item_list": {"items": [{
                "name": product.name,
                "sku": f"{product.id}",
                "price": str(product.price),
                "currency": "USD",
                "quantity": 1
            }]},
            "amount": {"total": str(product.price), "currency": "USD"},
            "description": product.description
        }]
    })

    if payment.create():
        for link in payment.links:
            if link.rel == "approval_url":
                return redirect(link.href)
    else:
        return render(request, "paypalapp/error.html", {"error": payment.error})
def execute_payment(request):
    payment_id = request.GET.get('paymentId')
    payer_id = request.GET.get('PayerID')

    payment = paypalrestsdk.Payment.find(payment_id)

    if payment.execute({"payer_id": payer_id}):
        return HttpResponse("Payment executed successfully")
    else:
        return HttpResponse(f"Payment failed: {payment.error}")