# Sample Statements Directory

This directory is for your credit card statement PDF files.

## Usage

Place your credit card statement PDFs in this directory and run the parser:

```bash
python parser.py sample_statements/your_statement.pdf
```

## Important Notes

⚠️ **SECURITY WARNING**: This directory is excluded from git via `.gitignore` to protect your financial data.

- **Never commit actual credit card statements to version control**
- **Keep your statements secure and private**
- **Delete statements after processing if they're no longer needed**

## Supported Statement Formats

The parser supports PDF statements from:

1. **Chase** - Chase Bank credit card statements
2. **American Express (Amex)** - American Express card statements
3. **Citi** - Citibank credit card statements
4. **Capital One** - Capital One card statements
5. **Discover** - Discover card statements

## File Naming Convention (Optional)

For better organization, consider naming your files like:

- `chase_statement_2024_01.pdf`
- `amex_statement_2024_01.pdf`
- `citi_statement_2024_01.pdf`
- `capital_one_statement_2024_01.pdf`
- `discover_statement_2024_01.pdf`

## Getting Started

1. Download your credit card statements in PDF format from your online banking portal
2. Save them to this directory
3. Run the parser to extract data

Example:
```bash
# Parse a single statement
python parser.py sample_statements/chase_statement.pdf

# Parse with JSON output
python parser.py sample_statements/chase_statement.pdf --json

# Parse with manual issuer specification
python parser.py sample_statements/statement.pdf --issuer chase
```

## Data Privacy

Your financial data is sensitive. This parser:
- ✅ Processes files locally on your machine
- ✅ Does not send data to external servers
- ✅ Stores nothing outside of your control
- ✅ Outputs data only where you specify

Always ensure you're following your financial institution's terms of service when downloading and processing statements.
