"""
Data Loading Module for Brent Oil Price Analysis

This module provides robust, modular functions for loading and validating
the Brent Oil Prices dataset and associated event data.

Author: Mohammed Sultan
Date: 2026-02-08
"""

import pandas as pd
import numpy as np
from pathlib import Path
from typing import Tuple, Optional
import warnings


class DataLoadError(Exception):
    """Custom exception for data loading errors."""
    pass


def load_brent_prices(
    filepath: str,
    validate: bool = True,
    handle_missing: str = 'ffill'
) -> pd.DataFrame:
    """
    Load Brent Oil Prices from CSV file with error handling and validation.
    
    Parameters
    ----------
    filepath : str
        Path to the BrentOilPrices.csv file
    validate : bool, default=True
        Whether to perform data validation checks
    handle_missing : str, default='ffill'
        How to handle missing values: 'ffill' (forward fill), 'drop', or 'keep'
        
    Returns
    -------
    pd.DataFrame
        DataFrame with DatetimeIndex and 'Price' column
        
    Raises
    ------
    DataLoadError
        If file not found, invalid format, or validation fails
        
    Examples
    --------
    >>> df = load_brent_prices('../data/BrentOilPrices.csv')
    >>> print(df.head())
    """
    # Validate file path
    file_path = Path(filepath)
    if not file_path.exists():
        raise DataLoadError(f"File not found: {filepath}")
    
    if not file_path.suffix == '.csv':
        raise DataLoadError(f"Expected CSV file, got: {file_path.suffix}")
    
    try:
        # Load data
        df = pd.read_csv(filepath)
        
        # Validate expected columns
        if 'Date' not in df.columns or 'Price' not in df.columns:
            raise DataLoadError(
                f"Expected columns 'Date' and 'Price', found: {df.columns.tolist()}"
            )
        
        # Parse dates with error handling
        try:
            df['Date'] = pd.to_datetime(df['Date'], format='%d-%b-%y')
        except Exception as e:
            # Try alternative date formats
            try:
                df['Date'] = pd.to_datetime(df['Date'], infer_datetime_format=True)
            except Exception:
                raise DataLoadError(f"Unable to parse dates: {str(e)}")
        
        # Sort by date and set index
        df = df.sort_values('Date')
        df = df.set_index('Date')
        
        # Validate price data
        if not pd.api.types.is_numeric_dtype(df['Price']):
            raise DataLoadError("Price column must contain numeric values")
        
        # Check for negative prices (only warn, as negative oil prices occurred in 2020)
        if (df['Price'] < 0).any():
            warnings.warn(
                "Negative prices detected. This may be valid (e.g., April 2020) "
                "or indicate data quality issues.",
                UserWarning
            )
        
        # Handle missing values
        missing_count = df['Price'].isnull().sum()
        if missing_count > 0:
            warnings.warn(f"Found {missing_count} missing values", UserWarning)
            
            if handle_missing == 'ffill':
                df['Price'] = df['Price'].fillna(method='ffill')
            elif handle_missing == 'drop':
                df = df.dropna()
            elif handle_missing != 'keep':
                raise ValueError(
                    f"Invalid handle_missing option: {handle_missing}. "
                    "Must be 'ffill', 'drop', or 'keep'"
                )
        
        # Check for duplicates
        duplicates = df.index.duplicated()
        if duplicates.any():
            warnings.warn(
                f"Found {duplicates.sum()} duplicate dates. Keeping first occurrence.",
                UserWarning
            )
            df = df[~duplicates]
        
        # Validation checks
        if validate:
            _validate_price_data(df)
        
        return df
        
    except pd.errors.EmptyDataError:
        raise DataLoadError("CSV file is empty")
    except pd.errors.ParserError as e:
        raise DataLoadError(f"Error parsing CSV: {str(e)}")
    except Exception as e:
        raise DataLoadError(f"Unexpected error loading data: {str(e)}")


def load_events(
    filepath: str,
    validate: bool = True
) -> pd.DataFrame:
    """
    Load key events database from CSV file.
    
    Parameters
    ----------
    filepath : str
        Path to the key_events.csv file
    validate : bool, default=True
        Whether to perform data validation checks
        
    Returns
    -------
    pd.DataFrame
        DataFrame with event information
        
    Raises
    ------
    DataLoadError
        If file not found, invalid format, or validation fails
        
    Examples
    --------
    >>> events = load_events('../data/key_events.csv')
    >>> print(events.shape)
    (15, 5)
    """
    # Validate file path
    file_path = Path(filepath)
    if not file_path.exists():
        raise DataLoadError(f"File not found: {filepath}")
    
    try:
        # Load data
        df = pd.read_csv(filepath)
        
        # Validate expected columns
        expected_cols = ['Date', 'Event', 'Type', 'Expected_Impact', 'Description']
        missing_cols = set(expected_cols) - set(df.columns)
        if missing_cols:
            raise DataLoadError(f"Missing required columns: {missing_cols}")
        
        # Parse dates
        try:
            df['Date'] = pd.to_datetime(df['Date'])
        except Exception as e:
            raise DataLoadError(f"Unable to parse event dates: {str(e)}")
        
        # Validate Type column
        valid_types = {'Geopolitical', 'Economic'}
        invalid_types = set(df['Type'].unique()) - valid_types
        if invalid_types:
            raise DataLoadError(
                f"Invalid event types found: {invalid_types}. "
                f"Must be one of: {valid_types}"
            )
        
        # Validate Expected_Impact column
        valid_impacts = {'Increase', 'Decrease', 'Mixed'}
        invalid_impacts = set(df['Expected_Impact'].unique()) - valid_impacts
        if invalid_impacts:
            raise DataLoadError(
                f"Invalid impact values found: {invalid_impacts}. "
                f"Must be one of: {valid_impacts}"
            )
        
        # Sort by date
        df = df.sort_values('Date')
        
        # Validation checks
        if validate:
            if len(df) < 10:
                warnings.warn(
                    f"Only {len(df)} events found. Expected at least 10-15 events.",
                    UserWarning
                )
            
            # Check for missing descriptions
            if df['Description'].isnull().any():
                warnings.warn("Some events are missing descriptions", UserWarning)
        
        return df
        
    except Exception as e:
        if isinstance(e, DataLoadError):
            raise
        raise DataLoadError(f"Unexpected error loading events: {str(e)}")


def load_all_data(
    prices_path: str = '../data/BrentOilPrices.csv',
    events_path: str = '../data/key_events.csv'
) -> Tuple[pd.DataFrame, pd.DataFrame]:
    """
    Load both prices and events data with error handling.
    
    Parameters
    ----------
    prices_path : str, default='../data/BrentOilPrices.csv'
        Path to prices CSV
    events_path : str, default='../data/key_events.csv'
        Path to events CSV
        
    Returns
    -------
    tuple of pd.DataFrame
        (prices_df, events_df)
        
    Raises
    ------
    DataLoadError
        If either file fails to load
        
    Examples
    --------
    >>> prices, events = load_all_data()
    >>> print(f"Loaded {len(prices)} price observations and {len(events)} events")
    """
    try:
        prices = load_brent_prices(prices_path)
        events = load_events(events_path)
        return prices, events
    except DataLoadError as e:
        raise DataLoadError(f"Failed to load data: {str(e)}")


def _validate_price_data(df: pd.DataFrame) -> None:
    """
    Internal validation function for price data.
    
    Parameters
    ----------
    df : pd.DataFrame
        DataFrame with price data
        
    Raises
    ------
    DataLoadError
        If validation fails
    """
    # Check minimum data requirements
    if len(df) < 100:
        raise DataLoadError(
            f"Insufficient data: only {len(df)} observations. Expected at least 100."
        )
    
    # Check for reasonable price range
    if df['Price'].min() < 0:
        # Allow negative prices but warn
        pass
    
    if df['Price'].max() > 500:
        warnings.warn(
            f"Unusually high price detected: ${df['Price'].max():.2f}. "
            "Please verify data quality.",
            UserWarning
        )
    
    # Check for extreme volatility (possible data errors)
    daily_changes = df['Price'].diff().abs()
    extreme_changes = daily_changes > 50  # $50 daily change
    if extreme_changes.any():
        warnings.warn(
            f"Found {extreme_changes.sum()} days with >$50 price changes. "
            "This may indicate data quality issues.",
            UserWarning
        )


if __name__ == "__main__":
    # Example usage
    try:
        print("Loading Brent Oil Prices...")
        prices = load_brent_prices('../data/BrentOilPrices.csv')
        print(f"✓ Loaded {len(prices)} price observations")
        print(f"  Date range: {prices.index.min()} to {prices.index.max()}")
        print(f"  Price range: ${prices['Price'].min():.2f} to ${prices['Price'].max():.2f}")
        
        print("\nLoading Events...")
        events = load_events('../data/key_events.csv')
        print(f"✓ Loaded {len(events)} events")
        print(f"  Event types: {events['Type'].value_counts().to_dict()}")
        
    except DataLoadError as e:
        print(f"✗ Error: {e}")
