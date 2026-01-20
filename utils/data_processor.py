def calculate_total_revenue(transactions):
    """Calculates total revenue from all transactions"""
    return sum(tx['Quantity'] * tx['UnitPrice'] for tx in transactions)

def region_wise_sales(transactions):
    """Analyzes sales by region and returns sorted statistics"""
    total_revenue = calculate_total_revenue(transactions)
    region_stats = {}

    # Aggregate data
    for tx in transactions:
        region = tx['Region']
        amount = tx['Quantity'] * tx['UnitPrice']
        
        if region not in region_stats:
            region_stats[region] = {'total_sales': 0.0, 'transaction_count': 0}
        
        region_stats[region]['total_sales'] += amount
        region_stats[region]['transaction_count'] += 1

    # Calculate percentages and format
    for region, data in region_stats.items():
        percentage = (data['total_sales'] / total_revenue * 100) if total_revenue > 0 else 0
        data['percentage'] = round(percentage, 2)

    # Sort by total_sales descending
    sorted_regions = dict(sorted(
        region_stats.items(), 
        key=lambda item: item[1]['total_sales'], 
        reverse=True
    ))
    
    return sorted_regions

def top_selling_products(transactions, n=5):
    """Finds top n products by total quantity sold"""
    product_map = {} # Key: ProductName, Value: [TotalQty, TotalRev]

    for tx in transactions:
        name = tx['ProductName']
        qty = tx['Quantity']
        rev = qty * tx['UnitPrice']
        
        if name not in product_map:
            product_map[name] = [0, 0.0]
        
        product_map[name][0] += qty
        product_map[name][1] += rev

    # Convert to list of tuples: (Name, Qty, Rev)
    product_list = [(name, stats[0], stats[1]) for name, stats in product_map.items()]
    
    # Sort by TotalQuantity (index 1) descending
    product_list.sort(key=lambda x: x[1], reverse=True)
    
    return product_list[:n]

def customer_analysis(transactions):
    """Analyzes customer purchase patterns"""
    cust_map = {}

    for tx in transactions:
        cid = tx['CustomerID']
        # If CustomerID is empty string, we might want to skip or label it
        if not cid: cid = "Unknown"
        
        amount = tx['Quantity'] * tx['UnitPrice']
        product = tx['ProductName']

        if cid not in cust_map:
            cust_map[cid] = {
                'total_spent': 0.0,
                'purchase_count': 0,
                'products_bought': set() # Use set for uniqueness
            }
        
        cust_map[cid]['total_spent'] += amount
        cust_map[cid]['purchase_count'] += 1
        cust_map[cid]['products_bought'].add(product)

    # Final calculations and conversion
    for cid, data in cust_map.items():
        data['avg_order_value'] = round(data['total_spent'] / data['purchase_count'], 2)
        # Convert set back to sorted list for the expected output
        data['products_bought'] = sorted(list(data['products_bought']))

    # Sort by total_spent descending
    sorted_customers = dict(sorted(
        cust_map.items(), 
        key=lambda item: item[1]['total_spent'], 
        reverse=True
    ))

    return sorted_customers

def daily_sales_trend(transactions):
    """
    Analyzes sales trends by date and returns a chronologically sorted dictionary.
    """
    daily_stats = {}

    for tx in transactions:
        date = tx['Date']
        revenue = tx['Quantity'] * tx['UnitPrice']
        customer = tx['CustomerID']

        if date not in daily_stats:
            daily_stats[date] = {
                'revenue': 0.0,
                'transaction_count': 0,
                'unique_customers': set() # Use a set to track unique IDs
            }
        
        daily_stats[date]['revenue'] += revenue
        daily_stats[date]['transaction_count'] += 1
        if customer: # Only add if CustomerID is not empty
            daily_stats[date]['unique_customers'].add(customer)

    # Convert sets to counts and sort keys (dates) chronologically
    sorted_dates = sorted(daily_stats.keys())
    
    final_trend = {}
    for date in sorted_dates:
        stats = daily_stats[date]
        final_trend[date] = {
            'revenue': round(stats['revenue'], 2),
            'transaction_count': stats['transaction_count'],
            'unique_customers': len(stats['unique_customers'])
        }
        
    return final_trend

def find_peak_sales_day(transactions):
    """
    Identifies the date with highest revenue.
    Returns: tuple (date, revenue, transaction_count)
    """
    # First, get the daily trend
    trend = daily_sales_trend(transactions)
    
    if not trend:
        return None

    # Find the date where revenue is maximum
    peak_date = max(trend, key=lambda d: trend[d]['revenue'])
    peak_data = trend[peak_date]
    
    return (peak_date, peak_data['revenue'], peak_data['transaction_count'])

def low_performing_products(transactions, threshold=10):
    """
    Identifies products with total quantity sold below the given threshold.
    Returns: list of tuples (ProductName, TotalQuantity, TotalRevenue)
    """
    product_totals = {}

    # 1. Aggregate quantity and revenue by product
    for tx in transactions:
        name = tx['ProductName']
        qty = tx['Quantity']
        rev = qty * tx['UnitPrice']

        if name not in product_totals:
            product_totals[name] = {'qty': 0, 'rev': 0.0}
        
        product_totals[name]['qty'] += qty
        product_totals[name]['rev'] += rev

    # 2. Filter products based on threshold and convert to list of tuples
    low_performers = [
        (name, data['qty'], data['rev']) 
        for name, data in product_totals.items() 
        if data['qty'] < threshold
    ]

    # 3. Sort by TotalQuantity (index 1) in ascending order
    low_performers.sort(key=lambda x: x[1])

    return low_performers