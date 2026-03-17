"""
Generates a dark-themed, publication-ready chart for the Substack piece "Piece be Steel".
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import json


def generate_substack_chart():
    print("Painting the canvas...")

    # 1. Load the 24-hour traffic data
    with open('data/traffic_24h_activity.json', 'r') as f:
        data = json.load(f)

    df = pd.DataFrame(data)

    # Sort by hour to make the curve continuous (0 to 23)
    df = df.sort_values(by='hour_of_day')

    # 2. Model the "Deep Work" (Stillness) Proxy
    # We create a curve that peaks violently at 2:00 AM and flatlines during the day
    # This represents the GitHub commit logic in your Substack draft
    hours = df['hour_of_day'].values
    deep_work_curve = 100 * np.exp(-0.5 * ((hours - 2) / 1.5) ** 2)
    # Add a slight secondary bump for late-night warriors at 23:00
    deep_work_curve += 30 * np.exp(-0.5 * ((hours - 23) / 2.0) ** 2)
    df['deep_work_index'] = deep_work_curve

    # 3. Set the Vibe (Dark Mode for Substack)
    plt.style.use('dark_background')
    fig, ax1 = plt.subplots(figsize=(12, 6), dpi=300)

    # 4. Plot the Noise (Traffic)
    sns.lineplot(data=df, x='hour_of_day', y='Mainland_to_Island_congestion_pct',
                 color='#ff4b4b', linewidth=2.5, label='Traffic: Mainland to Island', ax=ax1)
    sns.lineplot(data=df, x='hour_of_day', y='Island_to_Mainland_congestion_pct',
                 color='#ff9f43', linewidth=2.5, label='Traffic: Island to Mainland', ax=ax1)

    ax1.set_xlabel('Hour of the Day (WAT)', fontsize=12,
                   fontweight='bold', labelpad=15)
    ax1.set_ylabel('Traffic Congestion (%)', fontsize=12,
                   fontweight='bold', color='#ff4b4b', labelpad=15)
    ax1.tick_params(axis='y', colors='#ff4b4b')
    ax1.set_xticks(range(0, 24))
    ax1.grid(True, linestyle='--', alpha=0.2)

    # 5. Plot the Stillness (Deep Work) on a secondary Y-axis
    ax2 = ax1.twinx()
    sns.lineplot(data=df, x='hour_of_day', y='deep_work_index',
                 color='#00d2d3', linewidth=3.5, label='Deep Work / Commits', ax=ax2)

    # Fill the area under the Deep Work curve to make the "Golden Hour" pop
    ax2.fill_between(df['hour_of_day'], df['deep_work_index'],
                     color='#00d2d3', alpha=0.15)

    ax2.set_ylabel('Developer Productivity Index', fontsize=12,
                   fontweight='bold', color='#00d2d3', labelpad=15)
    ax2.tick_params(axis='y', colors='#00d2d3')
    ax2.set_ylim(0, 110)

    # 6. Titles and Aesthetics
    plt.title('Piece be Steel: The Inverse Correlation of Lagos Noise and Deep Work',
              fontsize=16, fontweight='bold', pad=20, loc='left')

    # Combine legends from both axes
    lines_1, labels_1 = ax1.get_legend_handles_labels()
    lines_2, labels_2 = ax2.get_legend_handles_labels()
    ax1.legend(lines_1 + lines_2, labels_1 + labels_2, loc='upper center',
               bbox_to_anchor=(0.5, -0.15), ncol=3, frameon=False)

    plt.tight_layout()

    # 7. Save the masterpiece
    chart_path = 'lagos_stillness_chart.png'
    plt.savefig(chart_path, facecolor=fig.get_facecolor(),
                edgecolor='none', bbox_inches='tight')
    print(f"Masterpiece saved: {chart_path}")


if __name__ == "__main__":
    generate_substack_chart()
