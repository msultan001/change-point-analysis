import sys
import os
from flask import Flask, jsonify, request
from flask_cors import CORS
import pandas as pd
import numpy as np

# Add project root to sys.path to import from src
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.data_loader import load_brent_prices, load_events

app = Flask(__name__)
CORS(app)

# Global variables to cache data
cached_prices = None
cached_events = None

def get_data_path(filename):
    return os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'data', filename))

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'healthy', 'message': 'Birhan Energies Change Point Analysis API is running'})

@app.route('/api/prices', methods=['GET'])
def get_prices():
    """
    Returns historical price data.
    Query params: start_date, end_date
    """
    global cached_prices
    try:
        if cached_prices is None:
             prices_path = get_data_path('BrentOilPrices.csv')
             cached_prices = load_brent_prices(prices_path)
             # Reset index to make Date a column for to_dict
             cached_prices = cached_prices.reset_index()
        
        df = cached_prices.copy()
        
        # Filter by date if provided
        start_date = request.args.get('start_date')
        end_date = request.args.get('end_date')
        
        if start_date:
            df = df[df['Date'] >= start_date]
        if end_date:
            df = df[df['Date'] <= end_date]
        
        # Ensure Date is string for JSON
        df['Date'] = df['Date'].dt.strftime('%Y-%m-%d')
            
        # Convert to records
        result = df[['Date', 'Price']].to_dict(orient='records')
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/events', methods=['GET'])
def get_events_data():
    """
    Returns key events.
    """
    global cached_events
    try:
        if cached_events is None:
             events_path = get_data_path('key_events.csv')
             cached_events = load_events(events_path)
        
        df = cached_events.copy()
        # Ensure Date is string for JSON
        if 'Date' in df.columns:
             df['Date'] = pd.to_datetime(df['Date']).dt.strftime('%Y-%m-%d')
             
        return jsonify(df.to_dict(orient='records'))
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/change-points', methods=['GET'])
def get_change_points():
    """
    Returns identified change points.
    MOCKED for now until Task 2 is complete.
    """
    # Mock data based on interim report findings
    mock_change_points = [
        {
            'date': '1999-03-01',
            'type': 'Regime Shift',
            'description': 'Start of Super-cycle',
            'mean_price_before': 18.5,
            'mean_price_after': 28.0,
            'confidence': 0.95
        },
        {
            'date': '2008-07-15',
            'type': 'Shock',
            'description': 'Financial Crisis Peak',
            'mean_price_before': 130.0,
            'mean_price_after': 60.0,
            'confidence': 0.98
        },
        {
            'date': '2014-11-27',
            'type': 'Regime Shift',
            'description': 'OPEC Maintain Production',
            'mean_price_before': 100.0,
            'mean_price_after': 55.0,
            'confidence': 0.92
        }
    ]
    return jsonify(mock_change_points)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
