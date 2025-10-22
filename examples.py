"""
Example usage of the credit card parser.
"""
from parser import CreditCardParser
import json


def example_basic_usage():
    """Basic usage example with auto-detection."""
    print("=" * 70)
    print("Example 1: Basic Usage with Auto-Detection")
    print("=" * 70)
    
    # Parse a statement with automatic issuer detection
    parser = CreditCardParser("sample_statements/chase_statement.pdf")
    statement_data = parser.parse()
    
    # Print the results
    print(statement_data)


def example_manual_issuer():
    """Example with manual issuer specification."""
    print("\n" + "=" * 70)
    print("Example 2: Manual Issuer Specification")
    print("=" * 70)
    
    # Parse with manually specified issuer
    parser = CreditCardParser("sample_statements/amex_statement.pdf")
    statement_data = parser.parse(issuer="American Express")
    
    print(statement_data)


def example_json_output():
    """Example with JSON output."""
    print("\n" + "=" * 70)
    print("Example 3: JSON Output")
    print("=" * 70)
    
    parser = CreditCardParser("sample_statements/citi_statement.pdf")
    statement_data = parser.parse()
    
    # Convert to JSON
    json_output = json.dumps(statement_data.to_dict(), indent=2)
    print(json_output)
    
    # Save to file
    with open("output.json", "w") as f:
        f.write(json_output)
    print("\nJSON output saved to: output.json")


def example_batch_processing():
    """Example of processing multiple statements."""
    print("\n" + "=" * 70)
    print("Example 4: Batch Processing Multiple Statements")
    print("=" * 70)
    
    statements = [
        "sample_statements/chase_statement.pdf",
        "sample_statements/amex_statement.pdf",
        "sample_statements/citi_statement.pdf",
        "sample_statements/capital_one_statement.pdf",
        "sample_statements/discover_statement.pdf"
    ]
    
    results = []
    
    for statement_path in statements:
        try:
            parser = CreditCardParser(statement_path)
            statement_data = parser.parse()
            results.append(statement_data.to_dict())
            print(f"✓ Successfully parsed: {statement_path}")
        except FileNotFoundError:
            print(f"✗ File not found: {statement_path}")
        except Exception as e:
            print(f"✗ Error parsing {statement_path}: {str(e)}")
    
    # Save all results
    with open("batch_results.json", "w") as f:
        json.dump(results, f, indent=2)
    
    print(f"\nProcessed {len(results)} statements")
    print("Results saved to: batch_results.json")


def example_accessing_data():
    """Example of accessing specific data fields."""
    print("\n" + "=" * 70)
    print("Example 5: Accessing Specific Data Fields")
    print("=" * 70)
    
    parser = CreditCardParser("sample_statements/chase_statement.pdf")
    statement_data = parser.parse()
    
    print(f"Issuer: {statement_data.issuer}")
    print(f"Card Last 4: {statement_data.card_last_four}")
    print(f"Statement Period: {statement_data.statement_period}")
    print(f"Payment Due Date: {statement_data.payment_due_date}")
    print(f"Total Balance: ${statement_data.total_balance:,.2f}")
    print(f"Number of Transactions: {len(statement_data.transactions) if statement_data.transactions else 0}")
    
    if statement_data.transactions:
        print("\nFirst 3 transactions:")
        for txn in statement_data.transactions[:3]:
            print(f"  {txn.date} - {txn.description}: ${txn.amount:.2f}")


if __name__ == "__main__":
    print("\n")
    print("╔" + "═" * 68 + "╗")
    print("║" + " " * 15 + "CREDIT CARD STATEMENT PARSER" + " " * 25 + "║")
    print("║" + " " * 22 + "Usage Examples" + " " * 32 + "║")
    print("╚" + "═" * 68 + "╝")
    print("\n")
    
    # Note: These examples require actual PDF files in the sample_statements directory
    print("NOTE: These examples require PDF files in the 'sample_statements' directory.")
    print("      Replace the file paths with your actual statement PDFs.\n")
    
    try:
        example_basic_usage()
    except Exception as e:
        print(f"Example 1 skipped: {str(e)}\n")
    
    try:
        example_manual_issuer()
    except Exception as e:
        print(f"Example 2 skipped: {str(e)}\n")
    
    try:
        example_json_output()
    except Exception as e:
        print(f"Example 3 skipped: {str(e)}\n")
    
    try:
        example_batch_processing()
    except Exception as e:
        print(f"Example 4 skipped: {str(e)}\n")
    
    try:
        example_accessing_data()
    except Exception as e:
        print(f"Example 5 skipped: {str(e)}\n")
