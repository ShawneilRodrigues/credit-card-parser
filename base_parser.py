"""
Base parser class for credit card statements.
"""
from abc import ABC, abstractmethod
import pdfplumber
import re
from typing import Optional, List
from models import StatementData, Transaction


class BaseParser(ABC):
    """Abstract base class for credit card statement parsers."""
    
    def __init__(self, pdf_path: str):
        """
        Initialize the parser.
        
        Args:
            pdf_path: Path to the PDF statement file
        """
        self.pdf_path = pdf_path
        self.text = ""
        self.pages_text = []
        
    def extract_text(self) -> str:
        """Extract text from PDF using pdfplumber."""
        try:
            with pdfplumber.open(self.pdf_path) as pdf:
                self.pages_text = []
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        self.pages_text.append(page_text)
                self.text = "\n".join(self.pages_text)
            return self.text
        except Exception as e:
            raise Exception(f"Error extracting text from PDF: {str(e)}")
    
    @abstractmethod
    def get_issuer_name(self) -> str:
        """Return the name of the credit card issuer."""
        pass
    
    @abstractmethod
    def parse(self) -> StatementData:
        """
        Parse the credit card statement and extract data.
        
        Returns:
            StatementData object with extracted information
        """
        pass
    
    def extract_pattern(self, pattern: str, text: Optional[str] = None, 
                       group: int = 1, flags: int = re.IGNORECASE) -> Optional[str]:
        """
        Helper method to extract data using regex pattern.
        
        Args:
            pattern: Regex pattern to search for
            text: Text to search in (defaults to self.text)
            group: Which capture group to return
            flags: Regex flags
            
        Returns:
            Matched string or None
        """
        search_text = text if text is not None else self.text
        match = re.search(pattern, search_text, flags)
        if match:
            return match.group(group).strip()
        return None
    
    def extract_all_patterns(self, pattern: str, text: Optional[str] = None,
                           flags: int = re.IGNORECASE) -> List[tuple]:
        """
        Helper method to extract all matches using regex pattern.
        
        Args:
            pattern: Regex pattern to search for
            text: Text to search in (defaults to self.text)
            flags: Regex flags
            
        Returns:
            List of match tuples
        """
        search_text = text if text is not None else self.text
        return re.findall(pattern, search_text, flags)
    
    def clean_amount(self, amount_str: str) -> float:
        """
        Clean and convert amount string to float.
        
        Args:
            amount_str: String representation of amount (e.g., "$1,234.56" or "1234.56")
            
        Returns:
            Float value
        """
        if not amount_str:
            return 0.0
        # Remove currency symbols, commas, and whitespace
        cleaned = re.sub(r'[$,\s]', '', amount_str)
        # Handle negative amounts in parentheses
        if '(' in cleaned and ')' in cleaned:
            cleaned = '-' + cleaned.replace('(', '').replace(')', '')
        try:
            return float(cleaned)
        except ValueError:
            return 0.0
