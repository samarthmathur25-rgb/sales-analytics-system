import os

def read_sales_data(filename):
    """Task 1.1: Reads sales data from file handling encoding issues"""
    encodings = ['utf-8', 'latin-1', 'cp1252']
    
    if not os.path.exists(filename):
        print(f"Error: The file '{filename}' was not found.")
        return []

    for encoding in encodings:
        try:
            with open(filename, 'r', encoding=encoding) as file:
                lines = file.readlines()
                if not lines:
                    return []
                # Skip header and remove empty lines
                return [line.strip() for line in lines[1:] if line.strip()]
        except (UnicodeDecodeError, LookupError):
            continue
    
    print("Error: Could not decode file.")
    return []

def parse_transactions(raw_lines):
    """Task 1.2: Parses raw lines into clean list of dictionaries"""
    transactions = []
    for line in raw_lines:
        fields = line.split('|')
        if len(fields) != 8:
            continue
        try:
            # Clean and convert
            qty = int(fields[4].replace(',', ''))
            price = float(fields[5].replace(',', ''))
            
            transactions.append({
                'TransactionID': fields[0],
                'Date': fields[1],
                'ProductID': fields[2],
                'ProductName': fields[3].replace(',', ' '),
                'Quantity': qty,
                'UnitPrice': price,
                'CustomerID': fields[6],
                'Region': fields[7]
            })
        except (ValueError, IndexError):
            continue
    return transactions

def validate_and_filter(transactions, region=None, min_amount=None, max_amount=None):
    """Task 1.3: Validates and applies optional filters"""
    valid_pool = []
    invalid_count = 0
    
    # Validation
    for tx in transactions:
        is_valid = (
            tx['TransactionID'].startswith('T') and
            tx['ProductID'].startswith('P') and
            tx['CustomerID'].startswith('C') and
            tx['Quantity'] > 0 and
            tx['UnitPrice'] > 0
        )
        if is_valid:
            valid_pool.append(tx)
        else:
            invalid_count += 1

    # Filtering
    filtered = valid_pool
    reg_filtered = 0
    amt_filtered = 0

    if region:
        pre_count = len(filtered)
        filtered = [t for t in filtered if t['Region'].lower() == region.lower()]
        reg_filtered = pre_count - len(filtered)

    if min_amount is not None or max_amount is not None:
        pre_count = len(filtered)
        temp = []
        for t in filtered:
            total = t['Quantity'] * t['UnitPrice']
            if (min_amount is None or total >= min_amount) and \
               (max_amount is None or total <= max_amount):
                temp.append(t)
        amt_filtered = pre_count - len(temp)
        filtered = temp

    summary = {
        'total_input': len(transactions),
        'invalid': invalid_count,
        'filtered_by_region': reg_filtered,
        'filtered_by_amount': amt_filtered,
        'final_count': len(filtered)
    }
    
    return filtered, invalid_count, summary
import os

def enrich_sales_data(transactions, product_mapping):
    """
    Enriches transaction data with API product information
    """
    enriched_list = []
    
    for trans in transactions:
        # 1. Extract numeric ID (e.g., 'P101' -> 101)
        raw_id = trans.get('ProductID', '')
        # Remove 'P' and convert to int
        numeric_id = int(raw_id.replace('P', '')) if raw_id.startswith('P') else None
        
        # 2. Check for match in API mapping
        if numeric_id in product_mapping:
            api_info = product_mapping[numeric_id]
            trans['API_Category'] = api_info.get('category')
            trans['API_Brand'] = api_info.get('brand')
            trans['API_Rating'] = api_info.get('rating')
            trans['API_Match'] = True
        else:
            # 3. Handle missing products
            trans['API_Category'] = None
            trans['API_Brand'] = None
            trans['API_Rating'] = None
            trans['API_Match'] = False
            
        enriched_list.append(trans)
    
    # Save the data to file after enrichment
    save_enriched_data(enriched_list)
    
    return enriched_list

def save_enriched_data(enriched_transactions, filename='data/enriched_sales_data.txt'):
    """
    Saves enriched transactions back to file in pipe-delimited format
    """
    # Ensure the directory exists
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    
    # Define the header including new API fields
    header = [
        'TransactionID', 'Date', 'ProductID', 'ProductName', 
        'Quantity', 'UnitPrice', 'CustomerID', 'Region',
        'API_Category', 'API_Brand', 'API_Rating', 'API_Match'
    ]
    
    try:
        with open(filename, 'w') as f:
            # Write header
            f.write('|'.join(header) + '\n')
            
            # Write data rows
            for trans in enriched_transactions:
                row = []
                for field in header:
                    val = trans.get(field)
                    # Handle None values gracefully
                    row.append(str(val) if val is not None else "")
                
                f.write('|'.join(row) + '\n')
        
        print(f"Success: Enriched data saved to {filename}")
        
    except Exception as e:
        print(f"Error saving enriched data: {e}")