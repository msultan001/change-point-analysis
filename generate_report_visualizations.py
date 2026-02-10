"""
Generate visualizations for Interim Report
Creates the two key figures referenced in the report:
1. Time series with moving averages and event markers
2. Price and volatility patterns
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# Set visualization style
sns.set_style('whitegrid')
plt.rcParams['figure.figsize'] = (16, 7)
plt.rcParams['font.size'] = 10

print("Loading data...")
# Load Brent Oil Prices data
df = pd.read_csv('data/BrentOilPrices.csv')
df['Date'] = pd.to_datetime(df['Date'])  # Simplified parsing
df = df.sort_values('Date')
df = df.set_index('Date')

# Load key events
events = pd.read_csv('data/key_events.csv')
events['Date'] = pd.to_datetime(events['Date'])


print("Calculating indicators...")
# Calculate moving averages
df['MA_30'] = df['Price'].rolling(window=30).mean()
df['MA_90'] = df['Price'].rolling(window=90).mean()
df['MA_365'] = df['Price'].rolling(window=365).mean()

# Calculate volatility
df['Volatility_30'] = df['Price'].rolling(window=30).std()
df['Volatility_90'] = df['Price'].rolling(window=90).std()

print("Creating Figure 1: Time Series with Moving Averages...")
# Figure 1: Price with moving averages
fig, ax = plt.subplots(figsize=(16, 7))

ax.plot(df.index, df['Price'], linewidth=0.8, alpha=0.5, color='gray', label='Daily Price')
ax.plot(df.index, df['MA_30'], linewidth=1.5, color='blue', label='30-Day MA')
ax.plot(df.index, df['MA_90'], linewidth=1.5, color='orange', label='90-Day MA')
ax.plot(df.index, df['MA_365'], linewidth=2, color='red', label='365-Day MA')

# Add event markers
for _, event in events.iterrows():
    if event['Date'] >= df.index.min() and event['Date'] <= df.index.max():
        ax.axvline(event['Date'], color='red', alpha=0.2, linestyle='--', linewidth=0.8)

ax.set_xlabel('Date', fontsize=12)
ax.set_ylabel('Price (USD/barrel)', fontsize=12)
ax.set_title('Figure 1: Brent Oil Prices with Moving Averages and Key Events', fontsize=14, fontweight='bold')
ax.legend(loc='upper left')
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('docs/figure1_price_moving_averages.png', dpi=300, bbox_inches='tight')
print("✓ Saved: docs/figure1_price_moving_averages.png")
plt.close()

print("Creating Figure 2: Price and Volatility Patterns...")
# Figure 2: Price and volatility
fig, axes = plt.subplots(2, 1, figsize=(16, 10), sharex=True)

# Price
axes[0].plot(df.index, df['Price'], linewidth=0.8, color='steelblue')
axes[0].set_ylabel('Price (USD/barrel)', fontsize=11)
axes[0].set_title('Figure 2: Brent Oil Price and Volatility Over Time', fontsize=14, fontweight='bold')
axes[0].grid(True, alpha=0.3)

# Add event markers to price plot
for _, event in events.iterrows():
    if event['Date'] >= df.index.min() and event['Date'] <= df.index.max():
        axes[0].axvline(event['Date'], color='red', alpha=0.2, linestyle='--', linewidth=0.8)

# Volatility
axes[1].plot(df.index, df['Volatility_30'], linewidth=1, color='orange', label='30-Day Volatility')
axes[1].plot(df.index, df['Volatility_90'], linewidth=1.5, color='darkred', label='90-Day Volatility')
axes[1].set_xlabel('Date', fontsize=11)
axes[1].set_ylabel('Volatility (Std Dev)', fontsize=11)
axes[1].set_title('Rolling Volatility Patterns', fontsize=12, fontweight='bold')
axes[1].legend()
axes[1].grid(True, alpha=0.3)

# Add event markers to volatility plot
for _, event in events.iterrows():
    if event['Date'] >= df.index.min() and event['Date'] <= df.index.max():
        axes[1].axvline(event['Date'], color='red', alpha=0.2, linestyle='--', linewidth=0.8)

plt.tight_layout()
plt.savefig('docs/figure2_price_volatility.png', dpi=300, bbox_inches='tight')
print("✓ Saved: docs/figure2_price_volatility.png")
plt.close()

print("\n✅ All visualizations generated successfully!")
print("Images saved to docs/ directory")
