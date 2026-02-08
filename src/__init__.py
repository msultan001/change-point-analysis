"""
Utilities package for Brent Oil Price Change Point Analysis

This package provides modular, reusable functions for:
- Data loading and validation
- Data preprocessing and feature engineering
- Error handling and logging

Modules:
    data_loader: Load and validate price and event data
    preprocessing: Preprocess time series for analysis

Usage:
    from src.data_loader import load_brent_prices, load_events
    from src.preprocessing import preprocess_for_modeling
    
    # Load data
    prices = load_brent_prices('../data/BrentOilPrices.csv')
    events = load_events('../data/key_events.csv')
    
    # Preprocess
    processed, metadata = preprocess_for_modeling(prices)
"""

__version__ = '0.1.0'
__author__ = 'Mohammed Sultan'

from .data_loader import (
    load_brent_prices,
    load_events,
    load_all_data,
    DataLoadError
)

from .preprocessing import (
    calculate_returns,
    make_stationary,
    detect_outliers,
    add_moving_averages,
    add_volatility,
    preprocess_for_modeling,
    PreprocessingError
)

__all__ = [
    'load_brent_prices',
    'load_events',
    'load_all_data',
    'DataLoadError',
    'calculate_returns',
    'make_stationary',
    'detect_outliers',
    'add_moving_averages',
    'add_volatility',
    'preprocess_for_modeling',
    'PreprocessingError',
]
