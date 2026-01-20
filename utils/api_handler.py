import requests

def fetch_all_products():
    """
    Fetches all products from DummyJSON API
    Returns: list of product dictionaries
    """
    url = "https://dummyjson.com/products?limit=100"
    
    try:
        response = requests.get(url, timeout=10)
        # Check if the request was successful
        response.raise_for_status()
        
        data = response.json()
        products = data.get('products', [])
        
        print(f"Success: Fetched {len(products)} products from API.")
        return products

    except requests.exceptions.RequestException as e:
        print(f"Failure: A connection error occurred: {e}")
        return []

def create_product_mapping(api_products):
    """
    Creates a mapping of product IDs to product info
    Parameters: api_products from fetch_all_products()
    Returns: dictionary mapping product IDs to info
    """
    product_mapping = {}
    
    for product in api_products:
        # Extract the ID to use as the key
        p_id = product.get('id')
        
        # Create the nested dictionary with specific fields
        product_mapping[p_id] = {
            'title': product.get('title'),
            'category': product.get('category'),
            'brand': product.get('brand'),
            'rating': product.get('rating'),
            'price': product.get('price')
        }
        
    return product_mapping