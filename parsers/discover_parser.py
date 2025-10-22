"""
Discover Credit Card Statement Parser
"""
import re
from base_parser import BaseParser
from models import StatementData, Transaction


class DiscoverParser(BaseParser):
    """Parser for Discover credit card statements."""
    
    def get_issuer_name(self) -> str:
        return "Discover"
    
    def parse(self) -> StatementData:
        """Parse Discover credit card statement."""
        self.extract_text()
        
        statement_data = StatementData(issuer=self.get_issuer_name())
        
        # Extract card last 4 digits
        # Pattern: "Account Number: 1234" or "Card ending in 1234"
        card_pattern = r'(?:Account\s+Number|Card\s+ending\s+in|ending\s+in).*?(\d{4})'
        statement_data.card_last_four = self.extract_pattern(card_pattern)
        
        # Extract statement period
        # Pattern: "Statement Period: 01/01/24 - 01/31/24"
        period_pattern = r'(?:Statement\s+Period|Billing\s+Period)[:\s]+(\d{2}/\d{2}/\d{2,4})\s*[-–to]+\s*(\d{2}/\d{2}/\d{2,4})'
        match = re.search(period_pattern, self.text, re.IGNORECASE)
        if match:
            statement_data.statement_period = f"{match.group(1)} - {match.group(2)}"
        
        # Extract payment due date
        # Pattern: "Payment Due Date: 02/15/2024"
        due_date_pattern = r'(?:Payment\s+)?Due\s+Date[:\s]+(\d{2}/\d{2}/\d{2,4})'
        statement_data.payment_due_date = self.extract_pattern(due_date_pattern)
        
        # Extract total balance
        # Pattern: "New Balance" or "Amount Due"
        balance_pattern = r'(?:New\s+Balance|Amount\s+Due|Total\s+Amount\s+Due|Balance)[:\s]+\$?([\d,]+\.\d{2})'
        balance_str = self.extract_pattern(balance_pattern)
        if balance_str:
            statement_data.total_balance = self.clean_amount(balance_str)
        
        # Extract transactions
        statement_data.transactions = self._extract_transactions()
        
        return statement_data
    
    def _extract_transactions(self):
        """Extract transaction details from Discover statement."""
        transactions = []
        
        # Pattern for transactions
        # Example: "01/15 AMAZON MARKETPLACE $123.45"
        txn_pattern = r'(\d{2}/\d{2})\s+([A-Za-z0-9\s\*\.\-#&,\']+?)\s+\$?([\d,]+\.\d{2})'
        
        matches = self.extract_all_patterns(txn_pattern)
        
        for match in matches:
            date_str, description, amount_str = match
            transactions.append(Transaction(
                date=date_str,
                description=description.strip(),
                amount=self.clean_amount(amount_str)
            ))
        
        return transactions
