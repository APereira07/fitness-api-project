"""
collect_data.py
================
This script collects exercise data from the Wger Workout API and saves it to a CSV file.

The Wger API provides a free, open-source database of exercises. We will fetch
exercise information including names, muscle groups, equipment, and categories.

API Documentation: https://wger.de/en/software/api
"""

import requests  # Library for making HTTP requests
import pandas as pd  # Library for data manipulation
import time  # Library for adding delays between requests
import os  # Library for file path operations


def get_api_resources(base_url, endpoint, params=None):
    """
    Fetch all resources from a paginated API endpoint.
    
    Parameters:
        base_url (str): The base URL of the Wger API
        endpoint (str): The API endpoint to fetch from
        params (dict): Query parameters
        
    Returns:
        list: List of all results from the endpoint
    """
    all_results = []
    url = f"{base_url}/{endpoint}"
    request_params = params.copy() if params else {}
    request_params['limit'] = 100  # Maximum results per page
    
    while url:
        try:
            response = requests.get(url, params=request_params, timeout=30)
            
            if response.status_code == 200:
                data = response.json()
                results = data.get('results', [])
                all_results.extend(results)
                
                # Get next page URL
                url = data.get('next')
                request_params = None  # URL already contains params
            else:
                print(f"  Warning: API request failed with status {response.status_code}")
                break
                
        except Exception as e:
            print(f"  Error: {str(e)}")
            break
    
    return all_results


def build_lookup_dicts(base_url):
    """
    Build lookup dictionaries for categories, muscles, and equipment.
    
    These dictionaries help translate IDs to human-readable names.
    
    Parameters:
        base_url (str): The base URL of the Wger API
        
    Returns:
        tuple: (categories, muscles, equipment) dictionaries mapping IDs to names
    """
    print("  Fetching API lookup tables...")
    
    # Get exercise categories (Abs, Arms, Legs, etc.)
    categories_raw = get_api_resources(base_url, 'exercisecategory')
    categories = {cat['id']: cat['name'] for cat in categories_raw}
    
    # Get muscles
    muscles_raw = get_api_resources(base_url, 'muscle')
    muscles = {m['id']: m['name'] for m in muscles_raw}
    
    # Get equipment
    equipment_raw = get_api_resources(base_url, 'equipment')
    equipment = {e['id']: e['name'] for e in equipment_raw}
    
    print(f"    - {len(categories)} categories")
    print(f"    - {len(muscles)} muscles")
    print(f"    - {len(equipment)} equipment types")
    
    return categories, muscles, equipment


def get_exercise_names(base_url):
    """
    Fetch exercise names from the translation endpoint.
    
    The exercise names are stored in the exercise-translation endpoint.
    
    Parameters:
        base_url (str): The base URL of the Wger API
        
    Returns:
        dict: Dictionary mapping exercise IDs to their English names
    """
    print("  Fetching exercise translations...")
    
    # Get all translations
    translations = get_api_resources(base_url, 'exercise-translation', {'language': 2})
    
    # Build a dictionary: exercise_id -> name
    name_map = {}
    for trans in translations:
        ex_id = trans.get('exercise')
        name = trans.get('name')
        if ex_id and name:
            name_map[ex_id] = name
    
    print(f"    - {len(name_map)} exercise translations")
    
    return name_map


def fetch_all_exercises(output_file='data/exercises.csv'):
    """
    Fetch all exercises from the Wger API and save to CSV.
    
    This function:
    1. Gets the list of all exercises from the API
    2. Translates IDs to human-readable names using lookup tables
    3. Saves all data to a CSV file
    
    Parameters:
        output_file (str): Path to save the CSV file
        
    Returns:
        pandas.DataFrame: The collected exercise data
    """
    
    # Base URL for the Wger API
    base_url = "https://wger.de/api/v2"
    
    # Parameters for the API request - only get English exercises
    params = {
        'language': 2,  # 2 = English
    }
    
    print("=" * 60)
    print("WGER API EXERCISE COLLECTOR")
    print("=" * 60)
    print("\nStep 1: Fetching lookup tables...")
    
    # Build lookup dictionaries for translation
    categories, muscles, equipment = build_lookup_dicts(base_url)
    
    # Get exercise name translations
    exercise_names = get_exercise_names(base_url)
    
    print("\nStep 2: Fetching exercises from Wger API...")
    print(f"URL: {base_url}/exercise/")
    print(f"Parameters: {params}")
    print()
    
    # List to store all exercises
    all_exercises = []
    
    try:
        # Get all exercises from the API
        exercises = get_api_resources(base_url, 'exercise', params)
        
        print(f"Total exercises found: {len(exercises)}")
        print()
        
        # Process each exercise
        for idx, ex in enumerate(exercises):
            # Print progress every 20 exercises
            if idx % 20 == 0:
                print(f"Processing exercise {idx + 1} of {len(exercises)}...")
            
            # Extract category name (translate ID to name)
            category_id = ex.get('category')
            category_name = categories.get(category_id) if category_id else None
            
            # Extract primary muscle names (list of IDs -> list of names)
            muscle_ids = ex.get('muscles', [])
            muscle_names = [muscles.get(mid) for mid in muscle_ids if muscles.get(mid)]
            
            # Extract secondary muscle names
            secondary_ids = ex.get('muscles_secondary', [])
            secondary_names = [muscles.get(sid) for sid in secondary_ids if muscles.get(sid)]
            
            # Extract equipment names
            equipment_ids = ex.get('equipment', [])
            equipment_names = [equipment.get(eid) for eid in equipment_ids if equipment.get(eid)]
            
            # Get the exercise name (from translations if available)
            ex_id = ex.get('id')
            name = exercise_names.get(ex_id) if ex_id else None
            
            # Create the exercise record
            record = {
                'exercise_id': ex_id,
                'name': name,
                'category': category_name,
                'primary_muscles': ', '.join(muscle_names) if muscle_names else 'Not specified',
                'secondary_muscles': ', '.join(secondary_names) if secondary_names else 'None',
                'equipment': ', '.join(equipment_names) if equipment_names else 'Bodyweight'
            }
            
            all_exercises.append(record)
            
            # Add a small delay to be nice to the API
            # This prevents overwhelming the server
            time.sleep(0.1)
        
        print(f"\nSuccessfully collected {len(all_exercises)} exercises!")
        
    except requests.exceptions.RequestException as e:
        # Handle network-related errors
        print(f"Network error occurred: {str(e)}")
        return None
    
    # Create a pandas DataFrame from the collected data
    # This makes it easy to work with and export to CSV
    df = pd.DataFrame(all_exercises)
    
    # Ensure the data directory exists
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    
    # Save the data to CSV
    # index=False prevents pandas from adding an extra index column
    df.to_csv(output_file, index=False)
    
    print(f"\nData saved to: {output_file}")
    print(f"Total rows: {len(df)}")
    print(f"Columns: {list(df.columns)}")
    
    # Show a preview of the data
    print("\n" + "=" * 60)
    print("DATA PREVIEW (first 5 rows):")
    print("=" * 60)
    print(df.head().to_string())
    
    return df


def main():
    """
    Main function to run the data collection process.
    
    This is the entry point of the script.
    """
    # Call the function to fetch all exercises
    # The data will be saved to data/exercises.csv
    df = fetch_all_exercises('data/exercises.csv')
    
    if df is not None:
        print("\n" + "=" * 60)
        print("DATA COLLECTION COMPLETE!")
        print("=" * 60)
    else:
        print("\nData collection failed. Please check your internet connection.")


# This condition checks if the script is being run directly
# (not imported as a module). This allows the code to be safely
# imported and reused in other scripts.
if __name__ == "__main__":
    main()
