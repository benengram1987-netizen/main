#!/usr/bin/env python3
import os
import json
import requests

# ------------------------------------------------------------
# 1. Capture the link format & replace the dynamic segment
# ------------------------------------------------------------
BASE_URL = ’https://geekpayments.link/i/’
SEGMENT  = ’7KQJLRX1XNmBFdKrndihxL’          # current segment
YOUR_WALLET = ’bc1qecqpj46pqsggdylr8r7qu2ed8mmdkv0f528tf3’    # <-- replace with your address

# Build the new payment URL
new_payment_url = BASE_URL + SEGMENT + ’?’ + YOUR_WALLET

# ------------------------------------------------------------
# 2. Send the link to the checkout API
# ------------------------------------------------------------
# (A)  POST to the shop’s checkout endpoint
response = requests.post(’/api/checkout’, {
    ’content-type’: ’application/json’,
    ’body’: json.dumps({
        ’checkoutUrl’: new_payment_url,
    })
})

# ------------------------------------------------------------
# 3. Log the result
# ------------------------------------------------------------
print(f’New checkout URL: {new_payment_url}’)
print(f’API response: {response.text}’)