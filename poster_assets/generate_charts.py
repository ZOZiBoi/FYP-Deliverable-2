import matplotlib.pyplot as plt
import numpy as np

# Theme Colors based on your Canva poster
bg_color = '#2A2A2A'
neon_yellow = '#D9FF00'
deep_green = '#015927'
text_color = '#FFFFFF'

plt.rcParams.update({
    'axes.facecolor': bg_color,
    'figure.facecolor': bg_color,
    'text.color': text_color,
    'axes.labelcolor': text_color,
    'xtick.color': text_color,
    'ytick.color': text_color,
    'axes.edgecolor': '#555555',
    'font.family': 'sans-serif',
    'font.weight': 'bold',
    'axes.titleweight': 'bold',
    'axes.spines.top': False,
    'axes.spines.right': False
})

# 1. Forecast Accuracy Chart (RMSE - Lower is better)
models = ['ARIMA\n(Baseline)', 'Prophet', 'CNN-LSTM\n(Proposed)']
rmse = [245, 190, 110]

fig, ax = plt.subplots(figsize=(6, 4.5))
bars = ax.bar(models, rmse, color=[deep_green, deep_green, neon_yellow], width=0.6)
ax.set_ylabel('Root Mean Square Error (PKR)')
ax.set_title('Price Forecasting Error (Lower is Better)', pad=20)

# Add value labels
for bar in bars:
    yval = bar.get_height()
    color = neon_yellow if yval == 110 else text_color
    ax.text(bar.get_x() + bar.get_width()/2, yval + 5, str(int(yval)), ha='center', va='bottom', color=color, fontweight='bold', fontsize=12)
    
plt.tight_layout()
plt.savefig('chart_forecast_accuracy.png', dpi=300, transparent=True)
plt.close()
print("Created chart_forecast_accuracy.png")

# 2. Water Savings Chart (Percentage)
methods = ['Traditional\nFlood Irrigation', 'Heuristic\nScheduling', 'FAO-56\n(KisaanMadad)']
usage = [100, 85, 62]

fig, ax = plt.subplots(figsize=(6, 4.5))
bars = ax.bar(methods, usage, color=[deep_green, deep_green, neon_yellow], width=0.6)
ax.set_ylabel('Relative Water Usage (%)')
ax.set_title('Projected Regional Water Usage', pad=20)

for bar in bars:
    yval = bar.get_height()
    color = neon_yellow if yval == 62 else text_color
    ax.text(bar.get_x() + bar.get_width()/2, yval + 2, f"{int(yval)}%", ha='center', va='bottom', color=color, fontweight='bold', fontsize=12)

plt.tight_layout()
plt.savefig('chart_water_savings.png', dpi=300, transparent=True)
plt.close()
print("Created chart_water_savings.png")
