
import requests

import requests
import pprint

def initiate_stk_push(mac_address, phone_number, site, site_package_id, amount, router_id):
    base_url = "https://connect.lightspeed24x7.com/api/hotspot"

    headers = {
        "Accept": "application/json, text/plain, */*",
        "Content-Type": "application/json",
        "Origin": "https://connect.lightspeed24x7.com",
        "Referer": "https://connect.lightspeed24x7.com/",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
        "Sec-Fetch-Dest": "empty",
        "Sec-Fetch-Mode": "cors",
        "Sec-Fetch-Site": "same-origin"
    }

    with requests.Session() as session:
        session.headers.update(headers)

        registration = session.post(
            f"{base_url}/device",
            json={
                "mac_address": mac_address,
                "site": site,
                "router_id": router_id
            },
            timeout=30
        )
        registration.raise_for_status()

        payment = session.post(
            f"{base_url}/pay",
            json={
                "mac_address": mac_address,
                "phone_number": phone_number,
                "site": site,
                "site_package_id": site_package_id,
                "amount": amount,
                "router_id": router_id
            },
            timeout=30
        )
        payment.raise_for_status()

        return payment.json()


def send_mpesa_callback(
    url="https://connect.lightspeed24x7.com/hotspot/mpesa/callback",
    originating_ip="196.201.212.74",
    amount=500,
    receipt_number="UL1G27ILI0",
    transaction_date=20261208063225,
    phone_number=254114068425,
    checkout_request_id="ws_CO_02122026210019101114068425",
    merchant_request_id="1d559413-38d7-4557-9fd7-94d509ae272c",
    business_shortcode="5461636",
    timeout=15
):
    payload = {
        "Body": {
            "stkCallback": {
                "CallbackMetadata": {
                    "Item": [
                        {"Name": "Amount", "Value": amount},
                        {"Name": "MpesaReceiptNumber", "Value": receipt_number},
                        {"Name": "Balance"},
                        {"Name": "TransactionDate", "Value": int(transaction_date)},
                        {"Name": "PhoneNumber", "Value": phone_number}
                    ]
                },
                "CheckoutRequestID": checkout_request_id,
                "MerchantRequestID": merchant_request_id,
                "ResultCode": 0,
                "ResultDesc": "The service request is processed successfully."
            }
        }
    }



    headers = {
        "accept": "*/*",
        "accept-encoding": "gzip",
        # "businessshortcode": business_shortcode,
        "cf-ipcountry": "KE",
        "connection": "keep-alive",
        "content-type": "application/json;charset=UTF-8",
        "user-agent": "ReactorNetty/1.3.8",
        "x-forwarded-for": originating_ip,
        "x-real-ip": originating_ip
    }
    pprint.pprint(payload)

    try:
        response = requests.post(
            url,
            json=payload,
            headers=headers,
            timeout=timeout
        )

        return {
            "success": response.ok,
            "status_code": response.status_code,
            "response": response.text,
            "error": None
        }

    except requests.exceptions.RequestException as error:
        return {
            "success": False,
            "status_code": None,
            "response": None,
            "error": str(error)
        }
