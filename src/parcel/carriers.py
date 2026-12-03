import os
import urllib.request


def book_pickup(shipment_id: str, timeout: float = 15.0) -> str:
    """Book a carrier pickup through the carrier's sandbox API and return its confirmation."""
    url = os.environ.get("CARRIER_SANDBOX_URL", "https://carrier-sandbox.invalid")
    for attempt in range(3):
        try:
            with urllib.request.urlopen(f"{url}/pickups/{shipment_id}", timeout=timeout) as response:
                return response.read().decode()
        except OSError:
            if attempt == 2:
                raise
