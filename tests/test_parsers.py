"""
Unit tests for credit card statement parsers.
"""
import pytest
from unittest.mock import Mock, patch, MagicMock
from models import StatementData, Transaction
from base_parser import BaseParser
from parsers import ChaseParser, AmexParser, CitiParser, CapitalOneParser, DiscoverParser
from parser import CreditCardParser


class TestModels:
    """Tests for data models."""
    
    def test_transaction_creation(self):
        """Test Transaction model creation."""
        txn = Transaction(
            date="01/15",
            description="AMAZON.COM",
            amount=123.45
        )
        assert txn.date == "01/15"
        assert txn.description == "AMAZON.COM"
        assert txn.amount == 123.45
    
    def test_transaction_to_dict(self):
        """Test Transaction to_dict conversion."""
        txn = Transaction(date="01/15", description="TEST", amount=50.00)
        txn_dict = txn.to_dict()
        assert txn_dict == {
            'date': '01/15',
            'description': 'TEST',
            'amount': 50.00
        }
    
    def test_statement_data_creation(self):
        """Test StatementData model creation."""
        data = StatementData(
            issuer="Chase",
            card_last_four="1234",
            statement_period="01/01/2024 - 01/31/2024",
            payment_due_date="02/15/2024",
            total_balance=1000.00
        )
        assert data.issuer == "Chase"
        assert data.card_last_four == "1234"
        assert data.total_balance == 1000.00
    
    def test_statement_data_to_dict(self):
        """Test StatementData to_dict conversion."""
        txn = Transaction(date="01/15", description="TEST", amount=50.00)
        data = StatementData(
            issuer="Chase",
            card_last_four="1234",
            transactions=[txn]
        )
        data_dict = data.to_dict()
        assert data_dict['issuer'] == "Chase"
        assert data_dict['card_last_four'] == "1234"
        assert len(data_dict['transactions']) == 1
        assert data_dict['transactions'][0]['amount'] == 50.00


class TestBaseParser:
    """Tests for BaseParser functionality."""
    
    @patch('pdfplumber.open')
    def test_extract_text(self, mock_pdf_open):
        """Test text extraction from PDF."""
        # Mock PDF structure
        mock_page = Mock()
        mock_page.extract_text.return_value = "Sample text"
        mock_pdf = Mock()
        mock_pdf.pages = [mock_page]
        mock_pdf.__enter__ = Mock(return_value=mock_pdf)
        mock_pdf.__exit__ = Mock(return_value=False)
        mock_pdf_open.return_value = mock_pdf
        
        # Create a concrete implementation for testing
        class TestParser(BaseParser):
            def get_issuer_name(self):
                return "Test"
            def parse(self):
                pass
        
        parser = TestParser("test.pdf")
        text = parser.extract_text()
        
        assert text == "Sample text"
        assert len(parser.pages_text) == 1
    
    def test_extract_pattern(self):
        """Test pattern extraction."""
        class TestParser(BaseParser):
            def get_issuer_name(self):
                return "Test"
            def parse(self):
                pass
        
        parser = TestParser("test.pdf")
        parser.text = "Account Number: 1234"
        
        result = parser.extract_pattern(r'Account Number:\s*(\d+)')
        assert result == "1234"
    
    def test_clean_amount(self):
        """Test amount cleaning."""
        class TestParser(BaseParser):
            def get_issuer_name(self):
                return "Test"
            def parse(self):
                pass
        
        parser = TestParser("test.pdf")
        
        assert parser.clean_amount("$1,234.56") == 1234.56
        assert parser.clean_amount("1234.56") == 1234.56
        assert parser.clean_amount("($100.00)") == -100.00


class TestChaseParser:
    """Tests for Chase parser."""
    
    @patch('pdfplumber.open')
    def test_chase_parser_card_extraction(self, mock_pdf_open):
        """Test Chase card number extraction."""
        mock_page = Mock()
        mock_page.extract_text.return_value = "Account Number: 1234"
        mock_pdf = Mock()
        mock_pdf.pages = [mock_page]
        mock_pdf.__enter__ = Mock(return_value=mock_pdf)
        mock_pdf.__exit__ = Mock(return_value=False)
        mock_pdf_open.return_value = mock_pdf
        
        parser = ChaseParser("test.pdf")
        parser.text = "Account ending in 1234"
        
        result = parser.extract_pattern(r'(?:Account\s+ending\s+in).*?(\d{4})')
        assert result == "1234"


class TestCreditCardParser:
    """Tests for main CreditCardParser."""
    
    @patch('pdfplumber.open')
    def test_detect_issuer_chase(self, mock_pdf_open):
        """Test Chase issuer detection."""
        mock_page = Mock()
        mock_page.extract_text.return_value = "JPMorgan Chase Bank Statement"
        mock_pdf = Mock()
        mock_pdf.pages = [mock_page]
        mock_pdf.__enter__ = Mock(return_value=mock_pdf)
        mock_pdf.__exit__ = Mock(return_value=False)
        mock_pdf_open.return_value = mock_pdf
        
        parser = CreditCardParser("test.pdf")
        issuer = parser.detect_issuer()
        
        assert issuer == "chase"
    
    @patch('pdfplumber.open')
    def test_detect_issuer_amex(self, mock_pdf_open):
        """Test Amex issuer detection."""
        mock_page = Mock()
        mock_page.extract_text.return_value = "American Express Statement"
        mock_pdf = Mock()
        mock_pdf.pages = [mock_page]
        mock_pdf.__enter__ = Mock(return_value=mock_pdf)
        mock_pdf.__exit__ = Mock(return_value=False)
        mock_pdf_open.return_value = mock_pdf
        
        parser = CreditCardParser("test.pdf")
        issuer = parser.detect_issuer()
        
        assert issuer == "american express"
    
    def test_unsupported_issuer(self):
        """Test handling of unsupported issuer."""
        parser = CreditCardParser("test.pdf")
        
        with pytest.raises(ValueError, match="Unsupported issuer"):
            parser.parse(issuer="unknown_bank")


class TestIntegration:
    """Integration tests."""
    
    def test_full_statement_parsing_structure(self):
        """Test that a statement can be parsed and has correct structure."""
        # This is a structure test without needing actual PDF files
        data = StatementData(
            issuer="Chase",
            card_last_four="1234",
            statement_period="01/01/2024 - 01/31/2024",
            payment_due_date="02/15/2024",
            total_balance=1234.56,
            transactions=[
                Transaction(date="01/15", description="AMAZON", amount=100.00),
                Transaction(date="01/16", description="STARBUCKS", amount=5.50)
            ]
        )
        
        # Test structure
        assert data.issuer is not None
        assert data.card_last_four is not None
        assert data.statement_period is not None
        assert data.payment_due_date is not None
        assert data.total_balance is not None
        assert len(data.transactions) == 2
        
        # Test string representation
        str_repr = str(data)
        assert "Chase" in str_repr
        assert "1234" in str_repr
        assert "1,234.56" in str_repr
        
        # Test dict conversion
        data_dict = data.to_dict()
        assert isinstance(data_dict, dict)
        assert 'issuer' in data_dict
        assert 'transactions' in data_dict


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
