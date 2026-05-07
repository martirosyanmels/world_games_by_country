import pandas as pd
import matplotlib.pyplot as plt

# Full dataset extracted from the image
data = {
    "Country/Territory": [
        "Philippines", "Brazil", "Turkey", "Mexico", "United States", "Chile", "Thailand", 
        "South Africa", "Argentina", "Vietnam", "Egypt", "Malaysia", "Portugal", "Colombia", 
        "United Arab Emirates", "Romania", "Netherlands", "Saudi Arabia", "Norway", "Greece", 
        "Serbia", "Kenya", "Bulgaria", "New Zealand", "France", "Australia", "Indonesia", 
        "Russia", "Croatia", "Sweden", "Worldwide", "Canada", "Germany", "Nigeria", 
        "United Kingdom", "Spain", "Singapore", "Denmark", "Italy", "India", "Taiwan", 
        "Israel", "Austria", "Switzerland", "South Korea", "Poland", "Hungary", "Belgium", 
        "Ireland", "Czechia", "China", "Hong Kong", "Ghana", "Japan", "Morocco"
    ],
    "Weekly_Hours": [
        11.14, 10.56, 10.11, 9.24, 9.09, 9.05, 8.53, 8.28, 8.26, 8.21, 8.13, 8.07, 8.03, 8.02, 
        7.56, 7.46, 7.45, 7.43, 7.43, 7.33, 7.32, 7.29, 7.26, 7.20, 7.16, 7.14, 7.13, 7.13, 
        7.09, 7.08, 6.56, 6.56, 6.54, 6.48, 6.38, 6.37, 6.33, 6.20, 6.19, 6.16, 6.03, 5.58, 
        5.55, 5.52, 5.48, 5.39, 5.39, 5.36, 5.32, 5.23, 5.12, 5.06, 4.41, 3.59, 2.36
    ]
}

df = pd.DataFrame(data)

# Save the full dataset to CSV
df.to_csv("weekly_gaming_time_2025.csv", index=False)

# Sort data for horizontal bar chart (ascending order)
df_sorted = df.sort_values(by="Weekly_Hours", ascending=True)

# Create the plot
plt.figure(figsize=(12, 16))
# Distinguish "Worldwide" with a different color (Grey)
colors = ['#4472c4' if c != 'Worldwide' else '#a6a6a6' for c in df_sorted['Country/Territory']]
bars = plt.barh(df_sorted['Country/Territory'], df_sorted['Weekly_Hours'], color=colors)

# Add data labels to the ends of the bars
for bar in bars:
    plt.text(bar.get_width() + 0.1, bar.get_y() + bar.get_height()/2, 
             f'{bar.get_width():.2f}', va='center', fontsize=9)

# Labels and Title
plt.title('Average weekly time spent playing video games in selected countries and\n'
          'territories as of 2nd quarter 2025 (in hours.minutes)', 
          fontsize=14, pad=20, fontweight='bold')
plt.xlabel('Time in hours.minutes', fontsize=12)
plt.xlim(0, 13)
plt.grid(axis='x', linestyle='--', alpha=0.6)
plt.tight_layout()

# Save and Show
plt.savefig("gaming_time_chart.png")
plt.show()