import httpx

class SabedaGuard:
  def __init__(self, endpoint: str = "http://localhost:8000"):
    self.endpoint = endpoint.rstrip("/")

def verify_payout(self, account_id: str, amount: float, kyc: bool = False, sanctioned: bool = False) -> dict:
    payload = {"account_id": account_id, "amount": amount, "kyc": kyc, "sanctioned": sanctioned}
    r = httpx.post(f"{self.endpoint}/auto-heal", json=payload, timeout=5.0)
    r.raise_for_status()
    return r.json()
