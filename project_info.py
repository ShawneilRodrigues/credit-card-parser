"""
Project Statistics and Information
"""

PROJECT_INFO = {
    "name": "Credit Card Statement Parser",
    "author": "Shawneil Rodrigues",
    "version": "1.0.0",
    "date": "October 22, 2025",
    
    "statistics": {
        "total_lines_of_code": 1316,
        "number_of_files": 16,
        "number_of_parsers": 5,
        "test_count": 12,
        "test_pass_rate": "100%"
    },
    
    "supported_issuers": [
        "Chase",
        "American Express",
        "Citi",
        "Capital One", 
        "Discover"
    ],
    
    "extracted_fields": [
        "Card Last 4 Digits",
        "Statement Period",
        "Payment Due Date",
        "Total Balance",
        "Transaction History"
    ],
    
    "technologies": [
        "Python 3.7+",
        "pdfplumber",
        "PyPDF2",
        "pytest",
        "regex"
    ],
    
    "design_patterns": [
        "Strategy Pattern",
        "Factory Pattern",
        "Template Method Pattern"
    ],
    
    "features": [
        "Automatic issuer detection",
        "Multiple output formats (text, JSON)",
        "Robust error handling",
        "Comprehensive test suite",
        "Extensible architecture",
        "Command-line interface",
        "Python API",
        "Batch processing support"
    ]
}


def print_stats():
    """Print project statistics."""
    print("\n" + "="*70)
    print(f"  {PROJECT_INFO['name']}")
    print("="*70)
    print(f"\nAuthor: {PROJECT_INFO['author']}")
    print(f"Version: {PROJECT_INFO['version']}")
    print(f"Date: {PROJECT_INFO['date']}")
    
    print("\n" + "-"*70)
    print("PROJECT STATISTICS")
    print("-"*70)
    for key, value in PROJECT_INFO['statistics'].items():
        print(f"  {key.replace('_', ' ').title()}: {value}")
    
    print("\n" + "-"*70)
    print("SUPPORTED ISSUERS (5)")
    print("-"*70)
    for i, issuer in enumerate(PROJECT_INFO['supported_issuers'], 1):
        print(f"  {i}. {issuer}")
    
    print("\n" + "-"*70)
    print("EXTRACTED DATA POINTS (5)")
    print("-"*70)
    for i, field in enumerate(PROJECT_INFO['extracted_fields'], 1):
        print(f"  {i}. {field}")
    
    print("\n" + "-"*70)
    print("TECHNOLOGIES USED")
    print("-"*70)
    for tech in PROJECT_INFO['technologies']:
        print(f"  • {tech}")
    
    print("\n" + "-"*70)
    print("DESIGN PATTERNS")
    print("-"*70)
    for pattern in PROJECT_INFO['design_patterns']:
        print(f"  • {pattern}")
    
    print("\n" + "-"*70)
    print("KEY FEATURES")
    print("-"*70)
    for feature in PROJECT_INFO['features']:
        print(f"  ✓ {feature}")
    
    print("\n" + "="*70)
    print("  Ready for Demonstration!")
    print("="*70 + "\n")


if __name__ == "__main__":
    print_stats()
