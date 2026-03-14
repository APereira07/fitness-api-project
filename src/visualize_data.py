"""
visualize_data.py
=================
This script creates visualizations from the cleaned exercise data.

Visualizations include:
- Number of exercises per muscle group
- Number of exercises per equipment type
- Additional charts for data exploration
"""

import pandas as pd  # Data manipulation
import matplotlib.pyplot as plt  # Plotting library
import os  # File path operations


def load_cleaned_data(file_path='data/exercises_cleaned.csv'):
    """
    Load the cleaned exercise data from CSV.
    
    Parameters:
        file_path (str): Path to the cleaned CSV file
        
    Returns:
        pandas.DataFrame: The cleaned data
    """
    if not os.path.exists(file_path):
        # Try to load the original file if cleaned doesn't exist
        print(f"Cleaned file not found. Trying original file...")
        file_path = 'data/exercises.csv'
        
    if not os.path.exists(file_path):
        print(f"Error: No data file found at {file_path}")
        return None
    
    df = pd.read_csv(file_path)
    print(f"Loaded {len(df)} exercises from {file_path}")
    
    return df


def plot_exercises_per_muscle_group(df, output_dir='data'):
    """
    Create a bar chart showing the number of exercises per muscle group.
    
    Parameters:
        df (pandas.DataFrame): The exercise data
        output_dir (str): Directory to save the chart
        
    Returns:
        str: Path to the saved chart
    """
    print("\n--- Creating: Exercises per Muscle Group Chart ---")
    
    # Set up the figure with a larger size for readability
    fig, ax = plt.subplots(figsize=(14, 8))
    
    # Count exercises by primary muscle group
    muscle_counts = df['primary_muscles'].value_counts()
    
    # Create a horizontal bar chart (easier to read muscle names)
    colors = plt.cm.viridis(range(0, 256, 256 // len(muscle_counts)))
    bars = ax.barh(
        muscle_counts.index, 
        muscle_counts.values, 
        color=colors
    )
    
    # Add value labels on the bars
    for bar, count in zip(bars, muscle_counts.values):
        ax.text(
            bar.get_width() + 0.5,  # Position to the right of the bar
            bar.get_y() + bar.get_height() / 2,  # Center vertically
            str(count),  # The count value
            va='center',  # Vertical alignment
            fontsize=9
        )
    
    # Set labels and title
    ax.set_xlabel('Number of Exercises', fontsize=12)
    ax.set_ylabel('Primary Muscle Group', fontsize=12)
    ax.set_title('Number of Exercises per Primary Muscle Group', fontsize=14, fontweight='bold')
    
    # Adjust layout to prevent label cutoff
    plt.tight_layout()
    
    # Save the figure
    output_path = os.path.join(output_dir, 'exercises_per_muscle_group.png')
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    plt.close()
    
    print(f"Saved: {output_path}")
    
    return output_path


def plot_exercises_per_equipment(df, output_dir='data'):
    """
    Create a bar chart showing the number of exercises per equipment type.
    
    Parameters:
        df (pandas.DataFrame: The exercise data
        output_dir (str): Directory to save the chart
        
    Returns:
        str: Path to the saved chart
    """
    print("\n--- Creating: Exercises per Equipment Chart ---")
    
    # Set up the figure
    fig, ax = plt.subplots(figsize=(12, 7))
    
    # Count exercises by equipment category
    equipment_counts = df['equipment_category'].value_counts()
    
    # Define colors for each equipment type
    colors = ['#2ecc71', '#3498db', '#e74c3c', '#f39c12', '#9b59b6', 
              '#1abc9c', '#34495e', '#e67e22', '#95a5a6']
    
    # Create a horizontal bar chart
    bars = ax.barh(
        equipment_counts.index, 
        equipment_counts.values, 
        color=colors[:len(equipment_counts)]
    )
    
    # Add value labels on the bars
    for bar, count in zip(bars, equipment_counts.values):
        ax.text(
            bar.get_width() + 0.5,
            bar.get_y() + bar.get_height() / 2,
            str(count),
            va='center',
            fontsize=10
        )
    
    # Set labels and title
    ax.set_xlabel('Number of Exercises', fontsize=12)
    ax.set_ylabel('Equipment Type', fontsize=12)
    ax.set_title('Number of Exercises per Equipment Type', fontsize=14, fontweight='bold')
    
    # Adjust layout
    plt.tight_layout()
    
    # Save the figure
    output_path = os.path.join(output_dir, 'exercises_per_equipment.png')
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    plt.close()
    
    print(f"Saved: {output_path}")
    
    return output_path


def plot_exercises_per_category(df, output_dir='data'):
    """
    Create a pie chart showing the distribution of exercises by category.
    
    Parameters:
        df (pandas.DataFrame): The exercise data
        output_dir (str): Directory to save the chart
        
    Returns:
        str: Path to the saved chart
    """
    print("\n--- Creating: Exercises per Category Pie Chart ---")
    
    # Set up the figure
    fig, ax = plt.subplots(figsize=(12, 8))
    
    # Count exercises by category
    category_counts = df['category'].value_counts()
    
    # Use a colorful palette
    colors = plt.cm.Set3(range(len(category_counts)))
    
    # Create pie chart with labels
    wedges, texts, autotexts = ax.pie(
        category_counts.values,
        labels=category_counts.index,
        autopct='%1.1f%%',
        colors=colors,
        startangle=90,
        pctdistance=0.75
    )
    
    # Make the percentage text bold
    for autotext in autotexts:
        autotext.set_fontsize(9)
        autotext.set_fontweight('bold')
    
    # Set title
    ax.set_title('Distribution of Exercises by Category', fontsize=14, fontweight='bold')
    
    # Add a legend
    ax.legend(
        wedges, 
        [f'{cat}: {count}' for cat, count in zip(category_counts.index, category_counts.values)],
        title="Categories",
        loc="center left",
        bbox_to_anchor=(1, 0, 0.5, 1)
    )
    
    # Adjust layout
    plt.tight_layout()
    
    # Save the figure
    output_path = os.path.join(output_dir, 'exercises_per_category.png')
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    plt.close()
    
    print(f"Saved: {output_path}")
    
    return output_path


def plot_top_muscles_bar(df, output_dir='data'):
    """
    Create a bar chart showing the top 15 most worked muscles.
    
    Parameters:
        df (pandas.DataFrame): The exercise data
        output_dir (str): Directory to save the chart
        
    Returns:
        str: Path to the saved chart
    """
    print("\n--- Creating: Top Muscles Bar Chart ---")
    
    # Set up the figure
    fig, ax = plt.subplots(figsize=(14, 8))
    
    # Get the top 15 muscles
    top_muscles = df['primary_muscles'].value_counts().head(15)
    
    # Create the bar chart
    colors = plt.cm.plasma(range(0, 256, 256 // len(top_muscles)))
    bars = ax.bar(range(len(top_muscles)), top_muscles.values, color=colors)
    
    # Set x-tick labels (muscle names)
    ax.set_xticks(range(len(top_muscles)))
    ax.set_xticklabels(top_muscles.index, rotation=45, ha='right')
    
    # Add value labels on top of bars
    for bar, count in zip(bars, top_muscles.values):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.5,
            str(count),
            ha='center',
            va='bottom',
            fontsize=9
        )
    
    # Set labels and title
    ax.set_xlabel('Muscle Group', fontsize=12)
    ax.set_ylabel('Number of Exercises', fontsize=12)
    ax.set_title('Top 15 Most Trained Muscle Groups', fontsize=14, fontweight='bold')
    
    # Adjust layout
    plt.tight_layout()
    
    # Save the figure
    output_path = os.path.join(output_dir, 'top_muscles.png')
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    plt.close()
    
    print(f"Saved: {output_path}")
    
    return output_path


def main():
    """
    Main function to run the visualization process.
    """
    print("=" * 60)
    print("EXERCISE DATA VISUALIZATION")
    print("=" * 60)
    
    # Load the cleaned data
    df = load_cleaned_data('data/exercises_cleaned.csv')
    
    if df is None:
        print("No data available for visualization.")
        return
    
    # Create output directory if it doesn't exist
    os.makedirs('data', exist_ok=True)
    
    # Generate all visualizations
    print("\nGenerating visualizations...")
    
    # 1. Exercises per muscle group
    plot_exercises_per_muscle_group(df, 'data')
    
    # 2. Exercises per equipment type
    plot_exercises_per_equipment(df, 'data')
    
    # 3. Exercises per category (pie chart)
    plot_exercises_per_category(df, 'data')
    
    # 4. Top muscles bar chart
    plot_top_muscles_bar(df, 'data')
    
    print("\n" + "=" * 60)
    print("VISUALIZATION COMPLETE!")
    print("=" * 60)
    print("\nGenerated charts:")
    print("  - data/exercises_per_muscle_group.png")
    print("  - data/exercises_per_equipment.png")
    print("  - data/exercises_per_category.png")
    print("  - data/top_muscles.png")


# Run the main function when the script is executed directly
if __name__ == "__main__":
    main()
