"""
Generic/Sample Credit Card Statement Parser
Handles educational sample statements and generic formats
"""
import re
from base_parser import BaseParser
from models import StatementData, Transaction


class GenericParser(BaseParser):
    """Parser for generic/sample credit card statements."""
    
    def get_issuer_name(self) -> str:
        return "Generic/Sample"
    
    def parse(self) -> StatementData:
        """Parse generic credit card statement."""
        self.extract_text()
        
        statement_data = StatementData(issuer=self.get_issuer_name())
        
        # Extract card last 4 digits
        # Pattern: "Account Number: 12345-67-8907" or similar
        card_pattern = r'Account\s+Number[:\s]+[\d\-]+(\d{4})'
        statement_data.card_last_four = self.extract_pattern(card_pattern)
        
        # Alternative pattern for account ending
        if not statement_data.card_last_four:
            card_pattern_alt = r'Account.*?(\d{4})'
            statement_data.card_last_four = self.extract_pattern(card_pattern_alt)
        
        # Extract statement period
        # Pattern: "Opening/Closing Date 11/27/XX – 12/26/XX"
        # Handle dates with actual years or XX placeholders
        period_pattern = r'Opening/Closing\s+Date\s+([\d/X]+)\s*[–\-—\u2013\u2014]+\s*([\d/X]+)'
        match = re.search(period_pattern, self.text, re.IGNORECASE)
        if match:
            statement_data.statement_period = f"{match.group(1)} - {match.group(2)}"
        
        # Alternative: Look for "Statement Period" or just date ranges
        if not statement_data.statement_period:
            period_pattern_alt = r'(?:Statement\s+Period|Billing\s+Period)[:\s]+([\d/X]+)\s*[–\-—\u2013\u2014]+\s*([\d/X]+)'
            match = re.search(period_pattern_alt, self.text, re.IGNORECASE)
            if match:
                statement_data.statement_period = f"{match.group(1)} - {match.group(2)}"
        
        # Extract payment due date
        # Pattern: "Payment Due Date: 1/23/XX" or "Due Date: 1/23/XX"
        # Handle dates with actual years or XX placeholders
        due_date_pattern = r'(?:Payment\s+)?Due\s+Date[:\s]+([\d/X]+)'
        statement_data.payment_due_date = self.extract_pattern(due_date_pattern)
        
        # Extract total balance
        # Pattern: "New Balance: $1,392.71" or "New Balance $1,392.71"
        balance_pattern = r'New\s+Balance[:\s]+\$?([\d,]+\.\d{2})'
        balance_str = self.extract_pattern(balance_pattern)
        if balance_str:
            statement_data.total_balance = self.clean_amount(balance_str)
        
        # Alternative: look for "Total Balance" or "Amount Due"
        if statement_data.total_balance is None:
            balance_pattern_alt = r'(?:Total\s+Balance|Amount\s+Due|Balance\s+Due)[:\s]+\$?([\d,]+\.\d{2})'
            balance_str = self.extract_pattern(balance_pattern_alt)
            if balance_str:
                statement_data.total_balance = self.clean_amount(balance_str)
        
        # Extract transactions (if present in the statement)
        statement_data.transactions = self._extract_transactions()
        
        return statement_data
    
    def _extract_transactions(self):
        """Extract transaction details from generic statement."""
        transactions = []
        
        # Try multiple transaction patterns
        # Pattern 1: Date Description Amount format
        txn_pattern1 = r'(\d{1,2}/\d{1,2}(?:/\d{2,4})?)\s+([A-Za-z0-9\s\*\.\-#&,\']+?)\s+\$?([\d,]+\.\d{2})'
        
        matches = self.extract_all_patterns(txn_pattern1)
        
        for match in matches:
            date_str, description, amount_str = match
            # Filter out obvious non-transactions (like totals, balances)
            desc_lower = description.lower().strip()
            if any(skip in desc_lower for skip in ['balance', 'payment', 'total', 'due', 'minimum', 'credit', 'rate', 'apr', 'charge summary']):
                continue
            
            transactions.append(Transaction(
                date=date_str,
                description=description.strip(),
                amount=self.clean_amount(amount_str)
            ))
        
        return transactions
