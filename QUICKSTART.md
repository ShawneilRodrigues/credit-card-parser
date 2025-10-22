# Quick Start Guide

Welcome to the Credit Card Statement Parser! This guide will help you get started quickly.

## ⚡ Quick Start (3 Steps)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run the Demo
```bash
python demo.py
```

### Step 3: Parse Your Statement
```bash
# Place your PDF in sample_statements/ folder
python parser.py sample_statements/your_statement.pdf
```

That's it! 🎉

---

## 🎯 What Does This Parser Do?

Extracts 5 key data points from credit card statements:

1. **Card Last 4 Digits** - e.g., "1234"
2. **Statement Period** - e.g., "01/01/2024 - 01/31/2024"
3. **Payment Due Date** - e.g., "02/15/2024"
4. **Total Balance** - e.g., "$1,234.56"
5. **Transactions** - Complete list with dates, descriptions, amounts

Supports 5 major issuers:
- Chase
- American Express
- Citi
- Capital One
- Discover

---

## 📖 Usage Examples

### Example 1: Basic Usage
```bash
python parser.py statement.pdf
```
Output: Formatted text with all extracted data

### Example 2: JSON Output
```bash
python parser.py statement.pdf --json
```
Output: JSON format for easy integration

### Example 3: Manual Issuer
```bash
python parser.py statement.pdf --issuer chase
```
Useful if auto-detection doesn't work

### Example 4: Save to File
```bash
python parser.py statement.pdf --json > output.json
```
Save results to a file

---

## 🐍 Python API

```python
from parser import CreditCardParser

# Parse a statement
parser = CreditCardParser("statement.pdf")
data = parser.parse()

# Access the data
print(f"Issuer: {data.issuer}")
print(f"Card: ****{data.card_last_four}")
print(f"Balance: ${data.total_balance:,.2f}")

# Loop through transactions
for txn in data.transactions:
    print(f"{txn.date}: {txn.description} - ${txn.amount:.2f}")
```

---

## 🧪 Testing

Run the test suite to verify everything works:

```bash
python -m pytest tests/ -v
```

Expected: All 12 tests should pass ✓

---

## 📁 Where to Put Your PDFs

1. Download credit card statements from your online banking
2. Save them to the `sample_statements/` directory
3. Run the parser as shown above

**Important:** The parser works with text-based PDFs (not scanned images).

---

## ❓ Common Questions

### Q: The parser can't detect my issuer?
**A:** Try specifying it manually:
```bash
python parser.py statement.pdf --issuer chase
```

### Q: Some fields are missing?
**A:** Different statement formats may vary. Check the issuer-specific parser in `parsers/` and adjust regex patterns if needed.

### Q: Can I add more issuers?
**A:** Yes! See the README.md "Extensibility" section for instructions.

### Q: Is my data safe?
**A:** Yes! All processing happens locally on your machine. No data is sent anywhere.

---

## 📚 More Information

- **Comprehensive Guide:** See `README.md`
- **Architecture Details:** See `SUBMISSION.md`
- **Usage Examples:** Run `python examples.py`
- **Interactive Demo:** Run `python demo.py`

---

## 🚀 Pro Tips

1. **Batch Processing:** Process multiple statements at once (see `examples.py`)
2. **JSON for Integration:** Use `--json` flag to integrate with other tools
3. **Verify Data:** Always double-check extracted data against original statements
4. **Keep Updated:** Different statement formats may need pattern updates

---

## 🆘 Need Help?

1. Check the `README.md` for detailed documentation
2. Run `python demo.py` to see working examples
3. Review code comments in parser files
4. Check test files for usage patterns

---

## 🎉 You're Ready!

Now you can:
- ✓ Parse credit card statements automatically
- ✓ Extract key financial data
- ✓ Export to JSON or text format
- ✓ Integrate with your own tools

Happy parsing! 📊
