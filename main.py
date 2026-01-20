import sys

def main():
    print("=" * 40)
    print("SALES ANALYTICS SYSTEM")
    print("=" * 40)

    try:
        # 1 & 2. Reading sales data
        print("\n[1/10] Reading sales data...")
        # Assuming you have a function read_sales_data() from Part 1
        raw_data = read_sales_data('data/sales_data.csv') 
        print(f"✓ Successfully read {len(raw_data)} transactions")

        # 3. Parsing and cleaning
        print("\n[2/10] Parsing and cleaning data...")
        transactions = parse_and_clean_data(raw_data)
        print(f"✓ Parsed {len(transactions)} records")

        # 4 & 5. Filter Options
        print("\n[3/10] Filter Options Available:")
        regions = sorted(list(set(t['region'] for t in transactions)))
        amounts = [t['amount'] for t in transactions]
        print(f"Regions: {', '.join(regions)}")
        print(f"Amount Range: ₹{min(amounts):,.0f} - ₹{max(amounts):,.0f}")

        do_filter = input("\nDo you want to filter data? (y/n): ").lower().strip()
        if do_filter == 'y':
            selected_region = input(f"Enter region ({'/'.join(regions)}): ")
            transactions = [t for t in transactions if t['region'] == selected_region]
            print(f"✓ Filter applied. Working with {len(transactions)} records.")

        # 6 & 7. Validation
        print("\n[4/10] Validating transactions...")
        valid_txns, invalid_txns = validate_transactions(transactions)
        print(f"✓ Valid: {len(valid_txns)} | Invalid: {len(invalid_txns)}")

        # 8. Analysis
        print("\n[5/10] Analyzing sales data...")
        # Assuming perform_analysis() returns your stats dictionary
        analysis_results = perform_analysis(valid_txns) 
        print("✓ Analysis complete")

        # 9. API Fetching
        print("\n[6/10] Fetching product data from API...")
        api_products = fetch_product_data() # Function from Part 3
        print(f"✓ Fetched {len(api_products)} products")

        # 10. Enrichment
        print("\n[7/10] Enriching sales data...")
        enriched_data = enrich_transactions(valid_txns, api_products)
        enriched_count = len([t for t in enriched_data if t.get('enriched')])
        success_rate = (enriched_count / len(valid_txns)) * 100
        print(f"✓ Enriched {enriched_count}/{len(valid_txns)} transactions ({success_rate:.1f}%)")

        # 11. Saving Enriched Data
        print("\n[8/10] Saving enriched data...")
        save_to_file(enriched_data, 'data/enriched_sales_data.txt')
        print("✓ Saved to: data/enriched_sales_data.txt")

        # 12. Report Generation
        print("\n[9/10] Generating report...")
        generate_sales_report(valid_txns, enriched_data, 'output/sales_report.txt')
        print("✓ Report saved to: output/sales_report.txt")

        # 13. Success
        print("\n[10/10] Process Complete!")
        print("=" * 40)

    except FileNotFoundError as e:
        print(f"\n❌ Error: Could not find data file. {e}")
    except Exception as e:
        print(f"\n❌ An unexpected error occurred: {e}")
        # Use this for debugging if the error is unclear:
        # import traceback; traceback.print_exc()

if __name__ == "__main__":
    main()