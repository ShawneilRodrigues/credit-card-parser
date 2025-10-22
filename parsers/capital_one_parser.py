"""
Capital One Credit Card Statement Parser
"""
import re
from base_parser import BaseParser
from models import StatementData, Transaction


class CapitalOneParser(BaseParser):
    """Parser for Capital One credit card statements."""
    
    def get_issuer_name(self) -> str:
        return "Capital One"
    
    def parse(self) -> StatementData:
        """Parse Capital One credit card statement."""
        self.extract_text()
        
        statement_data = StatementData(issuer=self.get_issuer_name())
        
        # Extract card last 4 digits
        # Pattern: "Account Number: ...1234" or "Card ending in 1234"
        card_pattern = r'(?:Account\s+Number|Card\s+ending\s+in|ending\s+in).*?(\d{4})'
        statement_data.card_last_four = self.extract_pattern(card_pattern)
        
        # Extract statement period
        # Pattern: "Statement Date: 01/31/2024" or range
        period_pattern = r'(?:Statement\s+Date|Billing\s+Period|Statement\s+Period)[:\s]+(\d{2}/\d{2}/\d{4})\s*(?:[-–to]+\s*(\d{2}/\d{2}/\d{4}))?'
        match = re.search(period_pattern, self.text, re.IGNORECASE)
        if match:
            if match.group(2):
                statement_data.statement_period = f"{match.group(1)} - {match.group(2)}"
            else:
                statement_data.statement_period = match.group(1)
        
        # Extract payment due date
        # Pattern: "Payment Due Date: 02/15/2024" or "Pay By: 02/15/2024"
        due_date_pattern = r'(?:Payment\s+)?(?:Due\s+Date|Pay\s+By)[:\s]+(\d{2}/\d{2}/\d{4})'
        statement_data.payment_due_date = self.extract_pattern(due_date_pattern)
        
        # Extract total balance
        # Pattern: "New Balance" or "Total Balance"
        balance_pattern = r'(?:New\s+Balance|Total\s+Balance|Amount\s+Due|Payment\s+Amount)[:\s]+\$?([\d,]+\.\d{2})'
        balance_str = self.extract_pattern(balance_pattern)
        if balance_str:
            statement_data.total_balance = self.clean_amount(balance_str)
        
        # Extract transactions
        statement_data.transactions = self._extract_transactions()
        
        return statement_data
    
    def _extract_transactions(self):
        """Extract transaction details from Capital One statement."""
        transactions = []
        
        # Pattern for transactions
        # Example: "01/15 WALMART #1234 $67.89"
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
