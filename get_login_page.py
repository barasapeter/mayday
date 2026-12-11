
import requests

url = "https://connect.lightspeed24x7.com/portal?site=EGERTON&router=f67301ac-3ecc-4071-bbeb-ba2a0b63ba5e&mac=E4%3AA7%3AA0%3AD7%3AD6%3A06&login=http%3A%2F%2Fhot.spot%2Flogin&orig=http%3A%2F%2Fwww.msftconnecttest.com%2Fredirect&err="

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
    "Accept-Encoding": "gzip, deflate, br",
    "Connection": "keep-alive",
    "Upgrade-Insecure-Requests": "1",
}

session = requests.Session()

try:
    response = session.get(
        url,
        headers=headers,
        timeout=30,
        allow_redirects=True
    )

    print("Status:", response.status_code)
    print("Final URL:", response.url)
    print("Content-Type:", response.headers.get("Content-Type"))
    print("\nReturned HTML:\n")

    print(response.text)

    with open("portal.html", "w", encoding="utf-8") as file:
        file.write(response.text)

    print("\nHTML saved to portal.html")

except requests.RequestException as error:
    print("Request failed:", error)
