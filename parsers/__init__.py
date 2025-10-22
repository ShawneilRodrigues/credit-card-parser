"""
Parser package initialization.
"""
from parsers.chase_parser import ChaseParser
from parsers.amex_parser import AmexParser
from parsers.citi_parser import CitiParser
from parsers.capital_one_parser import CapitalOneParser
from parsers.discover_parser import DiscoverParser
from parsers.generic_parser import GenericParser

__all__ = [
    'ChaseParser',
    'AmexParser',
    'CitiParser',
    'CapitalOneParser',
    'DiscoverParser',
    'GenericParser'
]
