"""
Citi Credit Card Statement Parser
"""
import re
from base_parser import BaseParser
from models import StatementData, Transaction


class CitiParser(BaseParser):
    """Parser for Citi credit card statements."""
    
    def get_issuer_name(self) -> str:
        return "Citi"
    
    def parse(self) -> StatementData:
        """Parse Citi credit card statement."""
        self.extract_text()
        
        statement_data = StatementData(issuer=self.get_issuer_name())
        
        # Extract card last 4 digits
        # Pattern: "Account Number: ...1234" or "Card ending in 1234"
        card_pattern = r'(?:Account\s+Number|Card\s+ending\s+in|Account\s+ending\s+in).*?(\d{4})'
        statement_data.card_last_four = self.extract_pattern(card_pattern)
        
        # Extract statement period
        # Pattern: "Statement Closing Date: 01/31/2024" with opening date elsewhere
        closing_pattern = r'(?:Statement\s+Closing\s+Date|Closing\s+Date)[:\s]+(\d{2}/\d{2}/\d{4})'
        opening_pattern = r'(?:Statement\s+Opening\s+Date|Opening\s+Date)[:\s]+(\d{2}/\d{2}/\d{4})'
        
        closing_date = self.extract_pattern(closing_pattern)
        opening_date = self.extract_pattern(opening_pattern)
        
        if opening_date and closing_date:
            statement_data.statement_period = f"{opening_date} - {closing_date}"
        elif closing_date:
            statement_data.statement_period = f"Closing: {closing_date}"
        
        # Extract payment due date
        # Pattern: "Payment Due Date: 02/15/2024"
        due_date_pattern = r'(?:Payment\s+)?Due\s+Date[:\s]+(\d{2}/\d{2}/\d{4})'
        statement_data.payment_due_date = self.extract_pattern(due_date_pattern)
        
        # Extract total balance
        # Pattern: "New Balance" or "Total Amount Due"
        balance_pattern = r'(?:New\s+Balance|Total\s+Amount\s+Due|Amount\s+Due)[:\s]+\$?([\d,]+\.\d{2})'
        balance_str = self.extract_pattern(balance_pattern)
        if balance_str:
            statement_data.total_balance = self.clean_amount(balance_str)
        
        # Extract transactions
        statement_data.transactions = self._extract_transactions()
        
        return statement_data
    
    def _extract_transactions(self):
        """Extract transaction details from Citi statement."""
        transactions = []
        
        # Pattern for transactions
        # Example: "01/15/2024 TARGET STORE #1234 $45.67"
        txn_pattern = r'(\d{2}/\d{2}/\d{4})\s+([A-Za-z0-9\s\*\.\-#&,\']+?)\s+\$?([\d,]+\.\d{2})'
        
        matches = self.extract_all_patterns(txn_pattern)
        
        for match in matches:
            date_str, description, amount_str = match
            transactions.append(Transaction(
                date=date_str,
                description=description.strip(),
                amount=self.clean_amount(amount_str)
            ))
        
        return transactions
