"""
Data Preprocessing Module for Time Series Analysis

This module provides modular functions for preprocessing Brent Oil Prices
including stationarity transformation, outlier detection, and feature engineering.

Author: Mohammed Sultan
Date: 2026-02-08
"""

import pandas as pd
import numpy as np
from typing import Tuple, Optional, Dict
import warnings
from scipy import stats


class PreprocessingError(Exception):
    """Custom exception for preprocessing errors."""
    pass


def calculate_returns(
    df: pd.DataFrame,
    price_col: str = 'Price',
    return_type: str = 'log'
) -> pd.Series:
    """
    Calculate returns from price series.
    
    Parameters
    ----------
    df : pd.DataFrame
        DataFrame with price data
    price_col : str, default='Price'
        Name of price column
    return_type : str, default='log'
        Type of returns: 'log' (log returns) or 'simple' (percentage returns)
        
    Returns
    -------
    pd.Series
        Returns series
        
    Raises
    ------
    PreprocessingError
        If price column not found or invalid return type
        
    Examples
    --------
    >>> returns = calculate_returns(df, return_type='log')
    >>> print(f"Mean return: {returns.mean():.4f}")
    """
    if price_col not in df.columns:
        raise PreprocessingError(f"Column '{price_col}' not found in DataFrame")
    
    try:
        if return_type == 'log':
            returns = np.log(df[price_col] / df[price_col].shift(1))
        elif return_type == 'simple':
            returns = df[price_col].pct_change()
        else:
            raise PreprocessingError(
                f"Invalid return_type: {return_type}. Must be 'log' or 'simple'"
            )
        
        return returns
        
    except Exception as e:
        raise PreprocessingError(f"Error calculating returns: {str(e)}")


def make_stationary(
    series: pd.Series,
    method: str = 'diff',
    order: int = 1
) -> pd.Series:
    """
    Transform non-stationary series to stationary.
    
    Parameters
    ----------
    series : pd.Series
        Time series to transform
    method : str, default='diff'
        Transformation method: 'diff' (differencing) or 'log_diff' (log differencing)
    order : int, default=1
        Order of differencing
        
    Returns
    -------
    pd.Series
        Transformed stationary series
        
    Raises
    ------
    PreprocessingError
        If invalid method or order
        
    Examples
    --------
    >>> stationary = make_stationary(df['Price'], method='diff')
    >>> print(f"Removed {stationary.isna().sum()} NaN values from differencing")
    """
    if order < 1:
        raise PreprocessingError("Order must be >= 1")
    
    if method not in ['diff', 'log_diff']:
        raise PreprocessingError(
            f"Invalid method: {method}. Must be 'diff' or 'log_diff'"
        )
    
    try:
        if method == 'log_diff':
            if (series <= 0).any():
                raise PreprocessingError(
                    "Cannot apply log transformation to non-positive values"
                )
            transformed = np.log(series).diff(order)
        else:  # diff
            transformed = series.diff(order)
        
        return transformed
        
    except Exception as e:
        raise PreprocessingError(f"Error in stationarity transformation: {str(e)}")


def detect_outliers(
    series: pd.Series,
    method: str = 'iqr',
    threshold: float = 3.0
) -> pd.Series:
    """
    Detect outliers in time series.
    
    Parameters
    ----------
    series : pd.Series
        Time series data
    method : str, default='iqr'
        Detection method: 'iqr' (interquartile range), 'zscore', or 'mad' (median absolute deviation)
    threshold : float, default=3.0
        Threshold for outlier detection (interpretation depends on method)
        
    Returns
    -------
    pd.Series
        Boolean series where True indicates outlier
        
    Raises
    ------
    PreprocessingError
        If invalid method
        
    Examples
    --------
    >>> outliers = detect_outliers(df['Price'], method='iqr')
    >>> print(f"Found {outliers.sum()} outliers ({outliers.sum()/len(outliers)*100:.1f}%)")
    """
    if method not in ['iqr', 'zscore', 'mad']:
        raise PreprocessingError(
            f"Invalid method: {method}. Must be 'iqr', 'zscore', or 'mad'"
        )
    
    try:
        clean_series = series.dropna()
        
        if method == 'iqr':
            Q1 = clean_series.quantile(0.25)
            Q3 = clean_series.quantile(0.75)
            IQR = Q3 - Q1
            lower_bound = Q1 - threshold * IQR
            upper_bound = Q3 + threshold * IQR
            is_outlier = (series < lower_bound) | (series > upper_bound)
            
        elif method == 'zscore':
            z_scores = np.abs(stats.zscore(clean_series, nan_policy='omit'))
            # Map back to original index
            is_outlier = pd.Series(False, index=series.index)
            is_outlier.loc[clean_series.index] = z_scores > threshold
            
        else:  # mad
            median = clean_series.median()
            mad = np.median(np.abs(clean_series - median))
            modified_z_scores = 0.6745 * (clean_series - median) / mad
            is_outlier = pd.Series(False, index=series.index)
            is_outlier.loc[clean_series.index] = np.abs(modified_z_scores) > threshold
        
        return is_outlier
        
    except Exception as e:
        raise PreprocessingError(f"Error detecting outliers: {str(e)}")


def add_moving_averages(
    df: pd.DataFrame,
    price_col: str = 'Price',
    windows: list = [30, 90, 365]
) -> pd.DataFrame:
    """
    Add moving average columns to DataFrame.
    
    Parameters
    ----------
    df : pd.DataFrame
        DataFrame with price data
    price_col : str, default='Price'
        Column name for price
    windows : list, default=[30, 90, 365]
        List of window sizes for moving averages
        
    Returns
    -------
    pd.DataFrame
        DataFrame with added MA columns
        
    Raises
    ------
    PreprocessingError
        If price column not found or invalid windows
        
    Examples
    --------
    >>> df_with_ma = add_moving_averages(df, windows=[30, 90])
    >>> print(df_with_ma.columns)
    """
    if price_col not in df.columns:
        raise PreprocessingError(f"Column '{price_col}' not found")
    
    if not isinstance(windows, list) or len(windows) == 0:
        raise PreprocessingError("Windows must be a non-empty list")
    
    if any(w <= 0 for w in windows):
        raise PreprocessingError("All window sizes must be positive")
    
    try:
        df_copy = df.copy()
        
        for window in windows:
            col_name = f'MA_{window}'
            df_copy[col_name] = df_copy[price_col].rolling(window=window).mean()
            
        return df_copy
        
    except Exception as e:
        raise PreprocessingError(f"Error calculating moving averages: {str(e)}")


def add_volatility(
    df: pd.DataFrame,
    price_col: str = 'Price',
    windows: list = [30, 90]
) -> pd.DataFrame:
    """
    Add rolling volatility (standard deviation) columns.
    
    Parameters
    ----------
    df : pd.DataFrame
        DataFrame with price data
    price_col : str, default='Price'
        Column name for price
    windows : list, default=[30, 90]
        List of window sizes for volatility calculation
        
    Returns
    -------
    pd.DataFrame
        DataFrame with added volatility columns
        
    Raises
    ------
    PreprocessingError
        If price column not found or invalid windows
        
    Examples
    --------
    >>> df_with_vol = add_volatility(df)
    >>> print(df_with_vol['Volatility_30'].describe())
    """
    if price_col not in df.columns:
        raise PreprocessingError(f"Column '{price_col}' not found")
    
    if not isinstance(windows, list) or len(windows) == 0:
        raise PreprocessingError("Windows must be a non-empty list")
    
    try:
        df_copy = df.copy()
        
        for window in windows:
            col_name = f'Volatility_{window}'
            df_copy[col_name] = df_copy[price_col].rolling(window=window).std()
            
        return df_copy
        
    except Exception as e:
        raise PreprocessingError(f"Error calculating volatility: {str(e)}")


def preprocess_for_modeling(
    df: pd.DataFrame,
    price_col: str = 'Price',
    add_features: bool = True,
    detect_outliers_flag: bool = True
) -> Tuple[pd.DataFrame, Dict]:
    """
    Complete preprocessing pipeline for modeling.
    
    Parameters
    ----------
    df : pd.DataFrame
        Raw price DataFrame
    price_col : str, default='Price'
        Column name for price
    add_features : bool, default=True
        Whether to add MA and volatility features
    detect_outliers_flag : bool, default=True
        Whether to detect and flag outliers
        
    Returns
    -------
    tuple
        (processed_df, metadata_dict)
        
    Raises
    ------
    PreprocessingError
        If preprocessing fails
        
    Examples
    --------
    >>> processed, metadata = preprocess_for_modeling(df)
    >>> print(f"Added {len(processed.columns) - len(df.columns)} new features")
    >>> print(f"Outliers: {metadata['outlier_count']}")
    """
    try:
        df_processed = df.copy()
        metadata = {}
        
        # Calculate returns
        df_processed['Returns'] = calculate_returns(df_processed, price_col, 'simple')
        df_processed['Log_Returns'] = calculate_returns(df_processed, price_col, 'log')
        
        # Calculate first difference (for stationarity)
        df_processed['Price_Diff'] = make_stationary(df_processed[price_col])
        
        # Add features if requested
        if add_features:
            df_processed = add_moving_averages(df_processed, price_col)
            df_processed = add_volatility(df_processed, price_col)
        
        # Detect outliers if requested
        if detect_outliers_flag:
            df_processed['Is_Outlier'] = detect_outliers(df_processed[price_col])
            metadata['outlier_count'] = df_processed['Is_Outlier'].sum()
            metadata['outlier_percentage'] = (
                metadata['outlier_count'] / len(df_processed) * 100
            )
        
        # Store metadata
        metadata['n_observations'] = len(df_processed)
        metadata['date_range'] = (df_processed.index.min(), df_processed.index.max())
        metadata['price_range'] = (
            df_processed[price_col].min(),
            df_processed[price_col].max()
        )
        metadata['missing_values'] = df_processed.isnull().sum().to_dict()
        metadata['columns_added'] = [
            col for col in df_processed.columns if col not in df.columns
        ]
        
        return df_processed, metadata
        
    except Exception as e:
        raise PreprocessingError(f"Preprocessing pipeline failed: {str(e)}")


if __name__ == "__main__":
    # Example usage
    from data_loader import load_brent_prices
    
    try:
        print("Loading data...")
        df = load_brent_prices('../data/BrentOilPrices.csv')
        
        print("\nPreprocessing data...")
        df_processed, metadata = preprocess_for_modeling(df)
        
        print(f"\n✓ Preprocessing complete!")
        print(f"  Observations: {metadata['n_observations']}")
        print(f"  Columns added: {len(metadata['columns_added'])}")
        print(f"  Outliers detected: {metadata.get('outlier_count', 0)}")
        print(f"  Date range: {metadata['date_range'][0]} to {metadata['date_range'][1]}")
        
        print(f"\n  New columns: {metadata['columns_added']}")
        
    except Exception as e:
        print(f"✗ Error: {e}")
