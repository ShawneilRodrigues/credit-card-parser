# Credit Card Statement Parser

A robust Python-based PDF parser that extracts key data points from credit card statements across 5 major credit card issuers.

## 🎯 Features

- **Multi-Issuer Support**: Parses statements from 5 major credit card providers:
  - Chase
  - American Express (Amex)
  - Citi
  - Capital One
  - Discover

- **5 Key Data Points Extracted**:
  1. **Card Last 4 Digits** - Identifies the specific card
  2. **Statement Period** - Billing cycle dates
  3. **Payment Due Date** - When payment is due
  4. **Total Balance** - Amount owed
  5. **Transactions List** - Detailed transaction history with dates, descriptions, and amounts

- **Auto-Detection**: Automatically identifies the credit card issuer from the PDF
- **Multiple Output Formats**: View results in formatted text or JSON
- **Batch Processing**: Process multiple statements at once
- **Extensible Architecture**: Easy to add new issuers or data fields

## 📋 Requirements

- Python 3.7+
- pdfplumber
- PyPDF2
- python-dateutil
- tabulate
- pytest (for testing)

## 🚀 Installation

1. Clone the repository:
```bash
git clone https://github.com/ShawneilRodrigues/credit-card-parser.git
cd credit-card-parser
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## 💻 Usage

### Basic Usage (Auto-Detection)

```bash
python parser.py path/to/statement.pdf
```

The parser will automatically detect the issuer and extract all data points.

### Specify Issuer Manually

```bash
python parser.py path/to/statement.pdf --issuer chase
```

Supported issuer values: `chase`, `amex`, `american express`, `citi`, `capital one`, `discover`

### JSON Output

```bash
python parser.py path/to/statement.pdf --json
```

Output will be in JSON format for easy integration with other tools.

### Python API Usage

```python
from parser import CreditCardParser

# Parse with auto-detection
parser = CreditCardParser("statement.pdf")
statement_data = parser.parse()

# Access extracted data
print(f"Issuer: {statement_data.issuer}")
print(f"Card: ****{statement_data.card_last_four}")
print(f"Balance: ${statement_data.total_balance:,.2f}")
print(f"Due Date: {statement_data.payment_due_date}")

# Get transactions
for transaction in statement_data.transactions:
    print(f"{transaction.date}: {transaction.description} - ${transaction.amount:.2f}")

# Convert to JSON
import json
json_data = json.dumps(statement_data.to_dict(), indent=2)
```

### Batch Processing

```python
from parser import CreditCardParser
import json

statements = ["chase.pdf", "amex.pdf", "citi.pdf"]
results = []

for statement_path in statements:
    parser = CreditCardParser(statement_path)
    statement_data = parser.parse()
    results.append(statement_data.to_dict())

# Save all results
with open("all_statements.json", "w") as f:
    json.dump(results, f, indent=2)
```

## 📁 Project Structure

```
credit-card-parser/
├── parser.py              # Main parser with auto-detection
├── base_parser.py         # Abstract base parser class
├── models.py              # Data models (StatementData, Transaction)
├── parsers/               # Issuer-specific parsers
│   ├── __init__.py
│   ├── chase_parser.py
│   ├── amex_parser.py
│   ├── citi_parser.py
│   ├── capital_one_parser.py
│   └── discover_parser.py
├── examples.py            # Usage examples
├── tests/                 # Test suite
│   ├── test_parsers.py
│   └── test_models.py
├── sample_statements/     # Sample PDFs (not included)
├── requirements.txt       # Python dependencies
├── .gitignore
└── README.md
```

## 🏗️ Architecture

### Design Patterns

1. **Strategy Pattern**: Each issuer has its own parser class implementing the `BaseParser` interface
2. **Factory Pattern**: `CreditCardParser` auto-detects and instantiates the appropriate parser
3. **Data Transfer Objects**: `StatementData` and `Transaction` models for clean data representation

### Key Components

- **BaseParser**: Abstract base class with common parsing utilities
- **Issuer Parsers**: Specialized parsers for each credit card company
- **CreditCardParser**: Main orchestrator with auto-detection
- **Models**: Data structures for parsed information

### Extensibility

Adding a new issuer is straightforward:

1. Create a new parser class inheriting from `BaseParser`
2. Implement the `parse()` method with issuer-specific regex patterns
3. Register the parser in `CreditCardParser.PARSERS` dictionary

```python
from base_parser import BaseParser
from models import StatementData

class NewIssuerParser(BaseParser):
    def get_issuer_name(self) -> str:
        return "New Issuer"
    
    def parse(self) -> StatementData:
        self.extract_text()
        # Implement extraction logic
        return statement_data
```

## 🧪 Testing

Run the test suite:

```bash
pytest tests/
```

Run tests with coverage:

```bash
pytest --cov=. tests/
```

## 📊 Sample Output

### Text Format
```
============================================================
Credit Card Statement - Chase
============================================================
Card Number: ****1234
Statement Period: 01/01/2024 - 01/31/2024
Payment Due Date: 02/15/2024
Total Balance: $1,234.56

Transactions: 15

Recent Transactions:
Date         Description                              Amount
------------------------------------------------------------
01/15        AMAZON.COM*AB1CD2EF3                   $  123.45
01/16        STARBUCKS #12345                       $    5.75
01/17        SHELL OIL 12345678                     $   45.00
01/18        WALMART #1234                          $   67.89
01/19        NETFLIX.COM                            $   15.99
... and 10 more transactions
============================================================
```

### JSON Format
```json
{
  "issuer": "Chase",
  "card_last_four": "1234",
  "statement_period": "01/01/2024 - 01/31/2024",
  "payment_due_date": "02/15/2024",
  "total_balance": 1234.56,
  "transactions": [
    {
      "date": "01/15",
      "description": "AMAZON.COM*AB1CD2EF3",
      "amount": 123.45
    }
  ]
}
```

## 🔍 How It Works

1. **PDF Text Extraction**: Uses `pdfplumber` to extract text from PDF files
2. **Issuer Detection**: Scans first few pages for issuer-specific keywords
3. **Pattern Matching**: Uses regex patterns tailored to each issuer's format
4. **Data Extraction**: Extracts 5 key data points using optimized patterns
5. **Data Validation**: Cleans and validates extracted data
6. **Structured Output**: Returns data in structured `StatementData` objects

## ⚠️ Limitations & Notes

- **PDF Format Dependency**: Works best with text-based PDFs (not scanned images)
- **Format Variations**: Different statement formats from the same issuer may require pattern adjustments
- **Privacy**: Never commit actual credit card statements to version control
- **Accuracy**: Always verify extracted data against original statements

## 🔒 Security & Privacy

- Add `*.pdf` to `.gitignore` to prevent committing statements
- Handle statement files securely
- Consider encryption for stored extracted data
- Sanitize outputs before sharing

## 🛠️ Troubleshooting

### Parser can't detect issuer
- Try specifying the issuer manually with `--issuer`
- Check if the PDF is text-based (not a scanned image)

### Missing data fields
- Different statement formats may use different field names
- Check the issuer-specific parser for the regex patterns
- Consider updating patterns for your statement format

### Incorrect transaction parsing
- Transaction formats vary between statement versions
- Update the transaction regex pattern in the issuer's parser

## 📝 Development

### Adding New Data Fields

To extract additional data points, modify:

1. `models.py` - Add new fields to `StatementData`
2. Issuer parsers - Add extraction logic in `parse()` method
3. `README.md` - Update documentation

### Code Style

- Follow PEP 8 guidelines
- Use type hints
- Document with docstrings
- Write unit tests for new features

## 📄 License

MIT License - See LICENSE file for details

## 👤 Author

**Shawneil Rodrigues**

## 🙏 Acknowledgments

- Built with `pdfplumber` for PDF text extraction
- Uses Python's `re` module for pattern matching
- Inspired by the need for automated financial document processing

## 📮 Contact

For questions, issues, or contributions, please open an issue on GitHub.

---

**Note**: This parser is designed for personal use with your own credit card statements. Always handle financial documents securely and never share sensitive information.