"""
Quick Start Demonstration
"""
import sys
from models import StatementData, Transaction
import json


def print_header(title):
    """Print a formatted header."""
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70 + "\n")


def demo_models():
    """Demonstrate the data models."""
    print_header("Demo 1: Data Models")
    
    # Create sample transactions
    transactions = [
        Transaction(date="01/15", description="AMAZON.COM*AB1CD2EF3", amount=123.45),
        Transaction(date="01/16", description="STARBUCKS #12345", amount=5.75),
        Transaction(date="01/17", description="SHELL OIL 12345678", amount=45.00),
        Transaction(date="01/18", description="WALMART #1234", amount=67.89),
        Transaction(date="01/19", description="NETFLIX.COM", amount=15.99)
    ]
    
    # Create statement data
    statement = StatementData(
        issuer="Chase",
        card_last_four="1234",
        statement_period="01/01/2024 - 01/31/2024",
        payment_due_date="02/15/2024",
        total_balance=1234.56,
        transactions=transactions
    )
    
    # Display formatted output
    print(statement)
    
    print("\n" + "-" * 70)
    print("JSON Output:")
    print("-" * 70)
    print(json.dumps(statement.to_dict(), indent=2))


def demo_supported_issuers():
    """Show supported issuers."""
    print_header("Demo 2: Supported Issuers")
    
    issuers = [
        ("Chase", "JPMorgan Chase Bank"),
        ("American Express", "American Express (Amex)"),
        ("Citi", "Citibank"),
        ("Capital One", "Capital One Financial"),
        ("Discover", "Discover Financial Services")
    ]
    
    print("The parser supports statements from the following issuers:\n")
    for i, (short_name, full_name) in enumerate(issuers, 1):
        print(f"  {i}. {short_name:20} - {full_name}")
    
    print("\n" + "=" * 70)
    print("\nData Points Extracted:")
    print("  1. Card Last 4 Digits")
    print("  2. Statement Period (Billing Cycle)")
    print("  3. Payment Due Date")
    print("  4. Total Balance/Amount Due")
    print("  5. Transaction History (Date, Description, Amount)")


def demo_usage_examples():
    """Show usage examples."""
    print_header("Demo 3: Usage Examples")
    
    print("Command Line Usage:")
    print("-" * 70)
    print("\n1. Basic usage (auto-detect issuer):")
    print("   $ python parser.py statement.pdf")
    
    print("\n2. Specify issuer manually:")
    print("   $ python parser.py statement.pdf --issuer chase")
    
    print("\n3. Output as JSON:")
    print("   $ python parser.py statement.pdf --json")
    
    print("\n4. Save JSON output to file:")
    print("   $ python parser.py statement.pdf --json > output.json")
    
    print("\n\nPython API Usage:")
    print("-" * 70)
    print("""
from parser import CreditCardParser

# Parse a statement
parser = CreditCardParser("statement.pdf")
statement_data = parser.parse()

# Access the data
print(f"Issuer: {statement_data.issuer}")
print(f"Balance: ${statement_data.total_balance:,.2f}")
print(f"Due Date: {statement_data.payment_due_date}")

# Iterate through transactions
for txn in statement_data.transactions:
    print(f"{txn.date}: {txn.description} - ${txn.amount:.2f}")
""")


def demo_architecture():
    """Show architecture overview."""
    print_header("Demo 4: Architecture Overview")
    
    print("""
Project Structure:
------------------
credit-card-parser/
├── parser.py              # Main parser with auto-detection
├── base_parser.py         # Abstract base class
├── models.py              # Data models
├── parsers/               # Issuer-specific parsers
│   ├── chase_parser.py
│   ├── amex_parser.py
│   ├── citi_parser.py
│   ├── capital_one_parser.py
│   └── discover_parser.py
├── tests/                 # Unit tests
├── examples.py            # Usage examples
└── requirements.txt       # Dependencies

Design Patterns:
----------------
1. Strategy Pattern: Each issuer has its own parser
2. Factory Pattern: Auto-detection and parser selection
3. Template Method: BaseParser defines common operations

Key Features:
-------------
✓ Automatic issuer detection
✓ Extensible architecture (easy to add new issuers)
✓ Regex-based pattern matching
✓ Robust error handling
✓ Multiple output formats (text, JSON)
✓ Comprehensive test suite
""")


def demo_installation():
    """Show installation steps."""
    print_header("Demo 5: Installation & Setup")
    
    print("""
1. Clone the repository:
   $ git clone https://github.com/ShawneilRodrigues/credit-card-parser.git
   $ cd credit-card-parser

2. Install dependencies:
   $ pip install -r requirements.txt

3. Run tests:
   $ pytest tests/ -v

4. Try examples:
   $ python examples.py

5. Parse your statement:
   $ python parser.py sample_statements/your_statement.pdf
""")


def demo_next_steps():
    """Show next steps."""
    print_header("Next Steps")
    
    print("""
To use this parser with your credit card statements:

1. Download PDF statements from your online banking portal
2. Place them in the 'sample_statements/' directory
3. Run the parser:
   
   $ python parser.py sample_statements/your_statement.pdf

4. Review the extracted data

Important Notes:
----------------
⚠️  PDF statements must be text-based (not scanned images)
⚠️  Keep your statements secure and never commit them to git
⚠️  Always verify extracted data against original statements
⚠️  Different statement formats may require pattern adjustments

For Questions or Issues:
------------------------
- Review the README.md for detailed documentation
- Check the examples.py for usage patterns
- Run tests to ensure everything works: pytest tests/
- Examine issuer-specific parsers in parsers/ directory
""")


def main():
    """Run all demonstrations."""
    print("\n")
    print("╔" + "═" * 68 + "╗")
    print("║" + " " * 15 + "CREDIT CARD STATEMENT PARSER" + " " * 25 + "║")
    print("║" + " " * 20 + "Quick Start Demonstration" + " " * 23 + "║")
    print("╚" + "═" * 68 + "╝")
    
    demo_models()
    demo_supported_issuers()
    demo_usage_examples()
    demo_architecture()
    demo_installation()
    demo_next_steps()
    
    print("\n" + "=" * 70)
    print("  Thank you for using Credit Card Statement Parser!")
    print("=" * 70 + "\n")


if __name__ == "__main__":
    main()
