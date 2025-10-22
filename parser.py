"""
Main credit card statement parser with auto-detection.
"""
import sys
import json
from typing import Optional
import pdfplumber
from models import StatementData
from parsers import (
    ChaseParser, 
    AmexParser, 
    CitiParser, 
    CapitalOneParser, 
    DiscoverParser,
    GenericParser
)


class CreditCardParser:
    """
    Main parser that automatically detects the credit card issuer
    and uses the appropriate parser.
    """
    
    # Map of issuer identifiers to parser classes
    PARSERS = {
        'chase': ChaseParser,
        'american express': AmexParser,
        'amex': AmexParser,
        'citi': CitiParser,
        'citibank': CitiParser,
        'capital one': CapitalOneParser,
        'discover': DiscoverParser,
        'generic': GenericParser,
        'sample': GenericParser,
    }
    
    def __init__(self, pdf_path: str):
        """
        Initialize the parser.
        
        Args:
            pdf_path: Path to the PDF statement file
        """
        self.pdf_path = pdf_path
    
    def detect_issuer(self) -> Optional[str]:
        """
        Detect the credit card issuer from the PDF.
        
        Returns:
            Issuer name (lowercase) or None if not detected
        """
        try:
            with pdfplumber.open(self.pdf_path) as pdf:
                # Check first few pages for issuer identification
                pages_to_check = min(3, len(pdf.pages))
                text = ""
                
                for i in range(pages_to_check):
                    page_text = pdf.pages[i].extract_text()
                    if page_text:
                        text += page_text.lower()
                
                # Check for issuer keywords
                if 'jpmorgan chase' in text or 'chase bank' in text or 'chase.com' in text:
                    return 'chase'
                elif 'american express' in text or 'amex' in text:
                    return 'american express'
                elif 'citibank' in text or 'citi.com' in text:
                    return 'citi'
                elif 'capital one' in text or 'capitalone.com' in text:
                    return 'capital one'
                elif 'discover' in text and ('discover.com' in text or 'discover card' in text):
                    return 'discover'
                # Check for sample/generic statements
                elif 'sample credit card statement' in text or 'building blocks' in text:
                    return 'generic'
                
                return None
        except Exception as e:
            print(f"Error detecting issuer: {str(e)}")
            return None
    
    def parse(self, issuer: Optional[str] = None) -> StatementData:
        """
        Parse the credit card statement.
        
        Args:
            issuer: Optional issuer name to use instead of auto-detection
            
        Returns:
            StatementData object with extracted information
        """
        # Detect issuer if not provided
        if issuer is None:
            issuer = self.detect_issuer()
        
        if issuer is None:
            raise ValueError(
                "Could not detect credit card issuer. "
                "Please specify the issuer manually using the --issuer parameter."
            )
        
        # Normalize issuer name
        issuer_lower = issuer.lower()
        
        # Get the appropriate parser
        parser_class = self.PARSERS.get(issuer_lower)
        
        if parser_class is None:
            raise ValueError(
                f"Unsupported issuer: {issuer}. "
                f"Supported issuers: {', '.join(sorted(set(self.PARSERS.keys())))}"
            )
        
        # Parse the statement
        parser = parser_class(self.pdf_path)
        return parser.parse()


def main():
    """Command-line interface for the parser."""
    if len(sys.argv) < 2:
        print("Usage: python parser.py <pdf_path> [--issuer <issuer_name>] [--json]")
        print("\nSupported issuers: Chase, American Express, Citi, Capital One, Discover")
        print("\nExample:")
        print("  python parser.py statement.pdf")
        print("  python parser.py statement.pdf --issuer chase")
        print("  python parser.py statement.pdf --json")
        sys.exit(1)
    
    pdf_path = sys.argv[1]
    issuer = None
    output_json = False
    
    # Parse command-line arguments
    i = 2
    while i < len(sys.argv):
        if sys.argv[i] == '--issuer' and i + 1 < len(sys.argv):
            issuer = sys.argv[i + 1]
            i += 2
        elif sys.argv[i] == '--json':
            output_json = True
            i += 1
        else:
            i += 1
    
    try:
        # Parse the statement
        parser = CreditCardParser(pdf_path)
        statement_data = parser.parse(issuer=issuer)
        
        # Output results
        if output_json:
            print(json.dumps(statement_data.to_dict(), indent=2))
        else:
            print(statement_data)
            
    except Exception as e:
        print(f"Error: {str(e)}")
        sys.exit(1)


if __name__ == '__main__':
    main()
