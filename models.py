"""
Data models for credit card statement parsing.
"""
from dataclasses import dataclass, asdict
from typing import Optional, List
from datetime import date


@dataclass
class Transaction:
    """Represents a single transaction."""
    date: str
    description: str
    amount: float
    
    def to_dict(self):
        return asdict(self)


@dataclass
class StatementData:
    """
    Container for parsed credit card statement data.
    
    Extracts 5 key data points:
    1. Card last 4 digits
    2. Statement period (billing cycle)
    3. Payment due date
    4. Total balance/amount due
    5. List of transactions
    """
    issuer: str
    card_last_four: Optional[str] = None
    statement_period: Optional[str] = None
    payment_due_date: Optional[str] = None
    total_balance: Optional[float] = None
    transactions: Optional[List[Transaction]] = None
    
    def to_dict(self):
        """Convert to dictionary for JSON serialization."""
        data = {
            'issuer': self.issuer,
            'card_last_four': self.card_last_four,
            'statement_period': self.statement_period,
            'payment_due_date': self.payment_due_date,
            'total_balance': self.total_balance,
            'transactions': [t.to_dict() for t in self.transactions] if self.transactions else []
        }
        return data
    
    def __str__(self):
        """Pretty print the statement data."""
        lines = [
            f"\n{'='*60}",
            f"Credit Card Statement - {self.issuer}",
            f"{'='*60}",
            f"Card Number: ****{self.card_last_four}" if self.card_last_four else "Card Number: N/A",
            f"Statement Period: {self.statement_period}" if self.statement_period else "Statement Period: N/A",
            f"Payment Due Date: {self.payment_due_date}" if self.payment_due_date else "Payment Due Date: N/A",
            f"Total Balance: ${self.total_balance:,.2f}" if self.total_balance is not None else "Total Balance: N/A",
            f"\nTransactions: {len(self.transactions) if self.transactions else 0}",
        ]
        
        if self.transactions and len(self.transactions) > 0:
            lines.append("\nRecent Transactions:")
            lines.append(f"{'Date':<12} {'Description':<40} {'Amount':>10}")
            lines.append("-" * 60)
            for txn in self.transactions[:5]:  # Show first 5 transactions
                lines.append(f"{txn.date:<12} {txn.description[:40]:<40} ${txn.amount:>9,.2f}")
            if len(self.transactions) > 5:
                lines.append(f"... and {len(self.transactions) - 5} more transactions")
        
        lines.append("="*60)
        return "\n".join(lines)
