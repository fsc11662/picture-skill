#!/usr/bin/env python3
"""
Bar Chart Generation Skill
Generates bar charts from user-provided data and returns SVG/PNG output.
"""

import argparse
import json
import sys
import base64
from io import BytesIO

try:
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
except ImportError:
    print(json.dumps({"error": "matplotlib not installed"}))
    sys.exit(1)


def generate_bar_chart(data, title="Bar Chart", xlabel="X", ylabel="Y", output_format="png"):
    """
    Generate a bar chart from provided data.

    Args:
        data: dict with 'labels' (list) and 'values' (list)
        title: chart title
        xlabel: x-axis label
        ylabel: y-axis label
        output_format: 'png' or 'svg'

    Returns:
        base64 encoded image string
    """
    if not data or 'labels' not in data or 'values' not in data:
        raise ValueError("Data must contain 'labels' and 'values' lists")

    labels = data['labels']
    values = data['values']

    if len(labels) != len(values):
        raise ValueError("Labels and values must have the same length")

    fig, ax = plt.subplots(figsize=(10, 6))

    colors = ['#4C72B0', '#DD8452', '#55A868', '#C44E52', '#8172B3',
              '#937860', '#DA8BC3', '#8C8C8C', '#CCB974', '#64B5CD']

    bars = ax.bar(labels, values, color=colors[:len(labels)], edgecolor='black', linewidth=0.5)

    for bar in bars:
        height = bar.get_height()
        ax.annotate(f'{height:.1f}',
                    xy=(bar.get_x() + bar.get_width() / 2, height),
                    xytext=(0, 3),
                    textcoords="offset points",
                    ha='center', va='bottom', fontsize=10)

    ax.set_xlabel(xlabel, fontsize=12)
    ax.set_ylabel(ylabel, fontsize=12)
    ax.set_title(title, fontsize=14, fontweight='bold')

    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

    plt.tight_layout()

    buffer = BytesIO()
    plt.savefig(buffer, format=output_format, dpi=150, bbox_inches='tight')
    buffer.seek(0)
    image_data = base64.b64encode(buffer.read()).decode('utf-8')
    plt.close()

    return image_data


def main():
    parser = argparse.ArgumentParser(description='Generate bar charts')
    parser.add_argument('--data', type=str, help='JSON string with labels and values')
    parser.add_argument('--title', type=str, default='Bar Chart', help='Chart title')
    parser.add_argument('--xlabel', type=str, default='X', help='X-axis label')
    parser.add_argument('--ylabel', type=str, default='Y', help='Y-axis label')
    parser.add_argument('--format', type=str, default='png', choices=['png', 'svg'], help='Output format')

    args = parser.parse_args()

    if args.data:
        data = json.loads(args.data)
    else:
        sample_data = {
            "labels": ["Category A", "Category B", "Category C", "Category D", "Category E"],
            "values": [23, 45, 12, 67, 34]
        }
        data = sample_data

    try:
        result = generate_bar_chart(data, args.title, args.xlabel, args.ylabel, args.format)
        output = {
            "success": True,
            "image": result,
            "format": args.format
        }
        print(json.dumps(output))
    except Exception as e:
        print(json.dumps({"error": str(e)}))


if __name__ == "__main__":
    main()
