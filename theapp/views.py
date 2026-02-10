
from django_daraja.mpesa.core import MpesaClient
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json


@csrf_exempt
def darajaapi(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)  # Parse JSON payload
            phone_number = data.get('phoneNumber')
            amount = data.get('amount')

            # Validate data
            if not phone_number or not amount:
                return JsonResponse({"status": "error", "message": "Missing phone number or amount in request."})

            # Convert amount to integer
            try:
                amount = int(amount)
            except ValueError:
                return JsonResponse({"status": "error", "message": "Invalid amount. Must be a number."})

            account_reference = 'eCommerce'
            transaction_desc = 'Payment'
            callback_url = 'https://darajambili.herokuapp.com/express-payment'

            # Assuming MpesaClient is correctly configured
            cl = MpesaClient()
            response = cl.stk_push(phone_number, amount, account_reference, transaction_desc, callback_url)

            if response.response_code == "0":  # Success
                return JsonResponse({"status": "success", "message": "Payment initiated successfully."})
            else:
                return JsonResponse({"status": "error", "message": "Payment initiation failed."})

        except json.JSONDecodeError:
            return JsonResponse({"status": "error", "message": "Invalid JSON format."})

    return JsonResponse({"status": "error", "message": "Invalid request method."})
