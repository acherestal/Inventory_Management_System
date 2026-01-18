import requests

BASE_URL = "https://world.openfoodfacts.org/api/v0/product"


def fetch_product(barcode: str):
    """Fetch product details from OpenFoodFacts by barcode.
    Returns a simplified dict or None if not found / error.
    """
    try:
        response = requests.get(f"{BASE_URL}/{barcode}.json", timeout=15)
    except requests.RequestException:
        return None

    if response.status_code != 200:
        return None

    data = response.json()
    if data.get("status") != 1:
        return None

    product = data.get("product", {})

    return {
        "name": product.get("product_name"),
        "brand": product.get("brands"),
        "ingredients": product.get("ingredients_text"),
    }
