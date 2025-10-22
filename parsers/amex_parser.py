"""
American Express (Amex) Credit Card Statement Parser
"""
import re
from base_parser import BaseParser
from models import StatementData, Transaction


class AmexParser(BaseParser):
    """Parser for American Express credit card statements."""
    
    def get_issuer_name(self) -> str:
        return "American Express"
    
    def parse(self) -> StatementData:
        """Parse American Express credit card statement."""
        self.extract_text()
        
        statement_data = StatementData(issuer=self.get_issuer_name())
        
        # Extract card last 4 digits
        # Pattern: "Card Ending: 1234" or "Account ending in 1-1234"
        card_pattern = r'(?:Card\s+Ending|Account\s+ending\s+in|Card\s+Number).*?(\d{4})'
        statement_data.card_last_four = self.extract_pattern(card_pattern)
        
        # Extract statement period
        # Pattern: "Statement Period: JAN 1, 2024 - JAN 31, 2024"
        period_pattern = r'(?:Statement\s+Period|Billing\s+Period)[:\s]+([A-Z]{3}\s+\d{1,2},\s+\d{4})\s*[-–to]+\s*([A-Z]{3}\s+\d{1,2},\s+\d{4})'
        match = re.search(period_pattern, self.text, re.IGNORECASE)
        if match:
            statement_data.statement_period = f"{match.group(1)} - {match.group(2)}"
        
        # Alternative date format for statement period
        if not statement_data.statement_period:
            period_pattern_alt = r'(?:Statement\s+Period|Billing\s+Period)[:\s]+(\d{1,2}/\d{1,2}/\d{2,4})\s*[-–to]+\s*(\d{1,2}/\d{1,2}/\d{2,4})'
            match = re.search(period_pattern_alt, self.text, re.IGNORECASE)
            if match:
                statement_data.statement_period = f"{match.group(1)} - {match.group(2)}"
        
        # Extract payment due date
        # Pattern: "Payment Due Date: FEB 15, 2024"
        due_date_pattern = r'(?:Payment\s+)?Due\s+Date[:\s]+([A-Z]{3}\s+\d{1,2},\s+\d{4})'
        statement_data.payment_due_date = self.extract_pattern(due_date_pattern)
        
        # Alternative date format for due date
        if not statement_data.payment_due_date:
            due_date_pattern_alt = r'(?:Payment\s+)?Due\s+Date[:\s]+(\d{1,2}/\d{1,2}/\d{2,4})'
            statement_data.payment_due_date = self.extract_pattern(due_date_pattern_alt)
        
        # Extract total balance
        # Pattern: "Total Balance" or "New Balance" or "Payment Due"
        balance_pattern = r'(?:Total\s+Balance|New\s+Balance|Payment\s+Due|Total\s+Amount\s+Due)[:\s]+\$?([\d,]+\.\d{2})'
        balance_str = self.extract_pattern(balance_pattern)
        if balance_str:
            statement_data.total_balance = self.clean_amount(balance_str)
        
        # Extract transactions
        statement_data.transactions = self._extract_transactions()
        
        return statement_data
    
    def _extract_transactions(self):
        """Extract transaction details from Amex statement."""
        transactions = []
        
        # Pattern for transactions
        # Example: "JAN 15 STARBUCKS #12345 $5.75"
        txn_pattern = r'([A-Z]{3}\s+\d{1,2})\s+([A-Za-z0-9\s\*\.\-#&,\']+?)\s+\$?([\d,]+\.\d{2})'
        
        matches = self.extract_all_patterns(txn_pattern)
        
        for match in matches:
            date_str, description, amount_str = match
            transactions.append(Transaction(
                date=date_str,
                description=description.strip(),
                amount=self.clean_amount(amount_str)
            ))
        
        return transactions
