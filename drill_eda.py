"""Core Skills Drill — Descriptive Analytics

Compute summary statistics, plot distributions, and create a correlation
heatmap for the sample sales dataset.

Usage:
    python drill_eda.py
"""
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


def compute_summary(df):
    """Compute summary statistics for all numeric columns.

    Args:
        df: pandas DataFrame with at least some numeric columns

    Returns:
        DataFrame containing count, mean, median, std, min, max
        for each numeric column. Save the result to output/summary.csv.
    """
    # TODO: Compute descriptive statistics (count, mean, median, std, min, max)
    #       for all numeric columns and save to output/summary.csv

    numeric_df = df.select_dtypes(include='number') #لازم نحدد الأعمدة الرقمية فقط
    
    summary = numeric_df.agg(['count', 'mean', 'median', 'std', 'min', 'max']) #نستخدم agg لتطبيق الدوال المطلوبة // agg() بتطبق عدة عمليات مرة واحدة.
    
    summary.to_csv('output/summary.csv') #نحفظ النتيجة في ملف   
    
    return summary


def plot_distributions(df, columns, output_path):
    """Create a 2x2 subplot figure with histograms for the specified columns.

    Args:
        df: pandas DataFrame
        columns: list of 4 column names to plot (use numeric columns)
        output_path: file path to save the figure (e.g., 'output/distributions.png')

    Returns:
        None — saves the figure to output_path
    """
    # TODO: Create a 2x2 figure with sns.histplot (KDE overlay) for each column
    #       Add titles, labels, and tight layout before saving
    fig, axes = plt.subplots(2, 2, figsize=(12,10)) #نحدد حجم الشكل ونقسمه إلى 2x2

    axes = axes.flatten() #نحول المصفوفة 2x2 إلى قائمة لتسهيل التكرار

    for i, col in enumerate(columns):
        sns.histplot(
            df[col],
            kde = True,
            ax = axes[i]
        )
        axes[i].set_title(f"Distribution of {col}")

    plt.tight_layout() #نضبط المسافات بين الرسومات

    plt.savefig(output_path) #نحفظ الشكل في المسار المحدد
    plt.close() #نغلق الشكل بعد الحفظ


def plot_correlation(df, output_path):
    """Compute Pearson correlation matrix and visualize as a heatmap.

    Args:
        df: pandas DataFrame with numeric columns
        output_path: file path to save the figure (e.g., 'output/correlation.png')

    Returns:
        None — saves the figure to output_path
    """
    # TODO: Compute the correlation matrix for numeric columns and
    #       visualize it as an annotated Seaborn heatmap
    numeric_df = df.select_dtypes(include='number') #نحدد الأعمدة الرقمية فقط   

    corr_matrix = numeric_df.corr(method='pearson') #نحسب مصفوفة الارتباط باستخدام طريقة بيرسون

    plt.figure(figsize=(10, 8))

    #heatmap بتعرض مصفوفة الارتباط بشكل رسومي، annot=True لعرض القيم داخل الخلايا، cmap لتحديد الألوان، center=0 لتحديد مركز الألوان عند الصفر
    sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f")

    plt.title("Correlation Heatmap")

    # ضبط المسافات بين العناصر في الشكل والحفظ
    plt.tight_layout()
    plt.savefig(output_path)


    plt.close()


def main():
    os.makedirs("output", exist_ok=True)

    df = pd.read_csv("data/sample_sales.csv")

    print(df.columns)

    df.columns = df.columns.str.strip().str.lower()

    df['revenue'] = df['quantity'] * df['unit_price']
    df['discount'] = 0

    summary = compute_summary(df)
    print(summary)

    numeric_cols = [
        'quantity',
        'unit_price',
        'revenue',
        'discount'
    ]

    plot_distributions(
        df,
        numeric_cols,
        'output/distributions.png'
    )

    plot_correlation(
        df,
        "output/correlation.png"
    )

    # TODO: Load the CSV from data/sample_sales.csv
    # TODO: Call compute_summary and save the result
    # TODO: Choose 4 numeric-friendly columns and call plot_distributions
    # TODO: Call plot_correlation

if __name__ == "__main__":
    main()
