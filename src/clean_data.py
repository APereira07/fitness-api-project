"""
clean_data.py
=============
This script cleans and structures the exercise data collected from the Wger API.

Data cleaning operations include:
- Handling missing values
- Standardizing text formats
- Creating derived columns
- Filtering and sorting data
"""

import pandas as pd  # Data manipulation library
import os  # File path operations


def load_data(file_path='data/exercises.csv'):
    """
    Load the raw exercise data from CSV file.
    
    Parameters:
        file_path (str): Path to the CSV file
        
    Returns:
        pandas.DataFrame: The loaded data
    """
    # Check if the file exists
    if not os.path.exists(file_path):
        print(f"Error: File not found: {file_path}")
        print("Please run collect_data.py first to gather the data.")
        return None
    
    # Read the CSV file into a DataFrame
    df = pd.read_csv(file_path)
    
    print(f"Loaded {len(df)} records from {file_path}")
    
    return df


def clean_exercise_data(df):
    """
    Clean and structure the exercise data.
    
    This function performs various cleaning operations:
    - Handle missing values
    - Standardize text formatting
    - Create new useful columns
    
    Parameters:
        df (pandas.DataFrame): The raw exercise data
        
    Returns:
        pandas.DataFrame: The cleaned data
    """
    print("\n" + "=" * 60)
    print("CLEANING DATA")
    print("=" * 60)
    
    # Make a copy to avoid modifying the original data
    df_clean = df.copy()
    
    # Display original info
    print(f"\nOriginal shape: {df_clean.shape}")
    print(f"Original columns: {list(df_clean.columns)}")
    
    # --- Step 1: Handle missing values ---
    print("\n--- Handling Missing Values ---")
    
    # Check for missing values in each column
    missing_counts = df_clean.isnull().sum()
    print(f"Missing values per column:\n{missing_counts[missing_counts > 0]}")
    
    # Fill missing primary_muscles with 'Not specified'
    df_clean['primary_muscles'] = df_clean['primary_muscles'].fillna('Not specified')
    
    # Fill missing secondary_muscles with 'None'
    df_clean['secondary_muscles'] = df_clean['secondary_muscles'].fillna('None')
    
    # Fill missing equipment with 'Bodyweight' (common for many exercises)
    df_clean['equipment'] = df_clean['equipment'].fillna('Bodyweight')
    
    # Fill missing category with 'General'
    df_clean['category'] = df_clean['category'].fillna('General')
    
    # --- Step 2: Standardize text format ---
    print("\n--- Standardizing Text Format ---")
    
    # Strip whitespace and capitalize first letter for name
    df_clean['name'] = df_clean['name'].str.strip().str.title()
    
    # Standardize equipment names (title case)
    df_clean['equipment'] = df_clean['equipment'].str.strip().str.title()
    
    # Standardize category names
    df_clean['category'] = df_clean['category'].str.strip().str.title()
    
    # --- Step 3: Create derived columns ---
    print("\n--- Creating Derived Columns ---")
    
    # Create a column that counts the number of primary muscles
    df_clean['primary_muscle_count'] = df_clean['primary_muscles'].apply(
        lambda x: len(x.split(', ')) if x and x != 'Not specified' else 0
    )
    
    # Create a simplified equipment category
    # This groups similar equipment types together
    def categorize_equipment(equipment):
        """Map specific equipment to broader categories."""
        equipment_lower = equipment.lower()
        
        if 'barbell' in equipment_lower or 'ez-bar' in equipment_lower:
            return 'Barbell'
        elif 'dumbbell' in equipment_lower:
            return 'Dumbbell'
        elif 'machine' in equipment_lower:
            return 'Machine'
        elif 'cable' in equipment_lower:
            return 'Cable'
        elif 'bodyweight' in equipment_lower or equipment_lower == 'none':
            return 'Bodyweight'
        elif 'kettlebell' in equipment_lower:
            return 'Kettlebell'
        elif 'resistance' in equipment_lower or 'band' in equipment_lower:
            return 'Resistance Band'
        else:
            return 'Other'
    
    df_clean['equipment_category'] = df_clean['equipment'].apply(categorize_equipment)
    
    # --- Step 4: Remove duplicates ---
    print("\n--- Removing Duplicates ---")
    
    # Check for duplicate exercise names
    duplicates = df_clean.duplicated(subset=['name'], keep='first')
    num_duplicates = duplicates.sum()
    print(f"Found {num_duplicates} duplicate exercise names")
    
    # Remove duplicates, keeping the first occurrence
    df_clean = df_clean.drop_duplicates(subset=['name'], keep='first')
    
    # --- Step 5: Sort the data ---
    print("\n--- Sorting Data ---")
    
    # Sort by category, then by primary muscles, then by name
    df_clean = df_clean.sort_values(
        by=['category', 'primary_muscles', 'name'],
        ascending=[True, True, True]
    ).reset_index(drop=True)
    
    # Display final info
    print(f"\nCleaned shape: {df_clean.shape}")
    print(f"Final columns: {list(df_clean.columns)}")
    
    return df_clean


def save_cleaned_data(df, output_file='data/exercises_cleaned.csv'):
    """
    Save the cleaned data to a CSV file.
    
    Parameters:
        df (pandas.DataFrame): The cleaned data
        output_file (str): Path to save the cleaned CSV
        
    Returns:
        bool: True if successful, False otherwise
    """
    # Ensure the data directory exists
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    
    # Save to CSV
    df.to_csv(output_file, index=False)
    
    print(f"\nCleaned data saved to: {output_file}")
    
    return True


def generate_data_summary(df):
    """
    Generate a summary of the cleaned data.
    
    This provides quick statistics about the dataset.
    
    Parameters:
        df (pandas.DataFrame): The cleaned data
    """
    print("\n" + "=" * 60)
    print("DATA SUMMARY")
    print("=" * 60)
    
    # Total number of exercises
    print(f"\nTotal exercises: {len(df)}")
    
    # Unique categories
    print(f"\nUnique categories: {df['category'].nunique()}")
    print(df['category'].value_counts().to_string())
    
    # Unique equipment types
    print(f"\nUnique equipment types: {df['equipment_category'].nunique()}")
    print(df['equipment_category'].value_counts().to_string())
    
    # Most common muscle groups
    print("\nTop 10 primary muscle groups:")
    print(df['primary_muscles'].value_counts().head(10).to_string())


def main():
    """
    Main function to run the data cleaning process.
    """
    # Step 1: Load the raw data
    print("Loading raw data...")
    df = load_data('data/exercises.csv')
    
    if df is None:
        return
    
    # Step 2: Clean the data
    df_cleaned = clean_exercise_data(df)
    
    # Step 3: Save the cleaned data
    save_cleaned_data(df_cleaned, 'data/exercises_cleaned.csv')
    
    # Step 4: Generate summary
    generate_data_summary(df_cleaned)
    
    print("\n" + "=" * 60)
    print("DATA CLEANING COMPLETE!")
    print("=" * 60)


# Run the main function when the script is executed directly
if __name__ == "__main__":
    main()
