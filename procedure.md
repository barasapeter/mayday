Here's what that URL gives us, and a valid request built from it.

## Extracted parameters

Parsing the query string of `https://connect.lightspeed24x7.com/portal?...`:

| Query key | Decoded value | Maps to JS var |
|---|---|---|
| `site` | `EGERTON` | `SITE` |
| `router` | `f67301ac-3ecc-4071-bbeb-ba2a0b63ba5e` | `ROUTER` |
| `mac` | `E4:A7:A0:D7:D6:06` | `MAC` |
| `login` | `http://hot.spot/login` | `LOGIN` |
| `orig` | `http://www.msftconnecttest.com/redirect` | `ORIG` |
| `err` | *(empty)* | `ERRMSG` (falsy — no banner error) |

So:
- **SITE** = `EGERTON` (Egerton University)
- **ROUTER** = `f67301ac-3ecc-4071-bbeb-ba2a0b63ba5e`
- **MAC** = `E4:A7:A0:D7:D6:06` (note: first byte `0xE4` → locally-administered bit = `0x04 & 0x02 = 0`, so **not** a private/random MAC — good, no MACFIX warning)
- **LOGIN** = `http://hot.spot/login` (where credentials get POSTed)
- **ORIG** = `http://www.msftconnecttest.com/redirect` (post-login destination)
- **API base** = `https://connect.lightspeed24x7.com/api`

## Base info (not device/session specific, but needed)

```http
GET https://connect.lightspeed24x7.com/api/hotspot/packages?site_code=EGERTON
```

Pick a package from the response. Say it returns one with `site_package_id: 7`, `title: "1 Hour"`, `site_price_kes: 20` (or `price_kes: 20`).

## Valid request sequence

### 1. Register the device (required first)

```http
POST https://connect.lightspeed24x7.com/api/hotspot/device
Content-Type: application/json

{
  "mac_address": "E4:A7:A0:D7:D6:06",
  "site": "EGERTON",
  "router_id": "f67301ac-3ecc-4071-bbeb-ba2a0b63ba5e"
}
```

### 2. Start payment

```http
POST https://connect.lightspeed24x7.com/api/hotspot/pay
Content-Type: application/json

{
  "mac_address": "E4:A7:A0:D7:D6:06",
  "phone_number": "254114068425",
  "site": "EGERTON",
  "site_package_id": "feaed9b8-2748-4288-a022-9427ed1a3805",
  "amount": 500,
  "router_id": "f67301ac-3ecc-4071-bbeb-ba2a0b63ba5e"
}
```

Response (expected): `{"payment_id": "<pid>"}`.

### 3. Poll payment status

```http
GET https://connect.lightspeed24x7.com/api/hotspot/payment/<pid>
```

Poll every ~3s (up to ~180s). Wait for `status` ∈ `success` / `completed` / `paid`.

### 4. Fetch credentials

```http
GET https://connect.lightspeed24x7.com/api/hotspot/credentials?payment_id=<pid>&mac=E4%3AA7%3AA0%3AD7%3AD6%3A06&site=EGERTON
```

Response: `{"username":"...","password":"..."}`.

### 5. Open session (POST to the router, not the API)

```
POST http://hot.spot/login
Content-Type: application/x-www-form-urlencoded

username=<user>&password=<pass>&dst=http%3A%2F%2Fwww.msftconnecttest.com%2Fredirect&popup=false
```

(This is the hidden `#loginForm` submission — `action` = `login` param, `dst` = `orig` param.)

---

## Minimal copy-paste (curl) for the payment itself

```bash
curl -X POST https://connect.lightspeed24x7.com/api/hotspot/pay \
  -H "Content-Type: application/json" \
  -d '{
    "mac_address": "E4:A7:A0:D7:D6:06",
    "phone_number": "254114068425",
    "site": "EGERTON",
    "site_package_id": "feaed9b8-2748-4288-a022-9427ed1a3805",
    "amount": 500,
    "router_id": "f67301ac-3ecc-4071-bbeb-ba2a0b63ba5e"
  }'
```

Replace `phone_number`, `site_package_id`, and `amount` with real values from the `/hotspot/packages?site_code=EGERTON` response and the phone you actually want charged.

Two notes:
- `amount` is sent from the client and should be server-validated against `site_package_id` — don't treat it as authoritative.
- `router_id` is optional in code, but this URL supplies it, so include it for fidelity.