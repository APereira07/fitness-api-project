# Workout and Exercise Trends Analysis Using a Fitness API

A Python project that collects exercise data from the Wger Workout API, cleans it, and creates visualizations to analyze exercise trends.

## Project Overview

This project demonstrates how to:
- Fetch data from a public REST API
- Clean and structure raw data using Pandas
- Generate visualizations with Matplotlib
- Perform basic data analysis

## How the Wger API Works

The Wger Workout API (https://wger.de) is a free, open-source database of exercises. It provides:

- **Exercise Information**: Names, descriptions, and categories
- **Muscle Groups**: Primary and secondary muscles targeted
- **Equipment**: What equipment is needed for each exercise
- **Language Support**: Exercises available in multiple languages

### API Endpoint Used

```
https://wger.de/api/v2/exercisebaseinfo
```

**Parameters:**
- `language=2`: English exercises
- `limit=100`: Results per page

**Response includes:**
- Exercise ID
- Exercise name
- Category (e.g., "Abs", "Arms", "Legs")
- Primary muscles
- Secondary muscles
- Equipment required

## Project Structure

```
fitness-api-project/
├── data/
│   ├── exercises.csv          # Raw data from API
│   └── exercises_cleaned.csv   # Cleaned data
├── src/
│   ├── collect_data.py         # Fetches data from API
│   ├── clean_data.py           # Cleans and structures data
│   └── visualize_data.py       # Creates visualizations
├── notebooks/
│   └── analysis.ipynb          # Jupyter notebook for analysis
├── requirements.txt           # Python dependencies
├── README.md                   # This file
└── .gitignore                  # Git ignore patterns
```

## Setup Instructions

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Installation

1. **Clone or download this repository**

2. **Create a virtual environment (recommended)**
   ```bash
   # On Windows
   python -m venv venv
   venv\Scripts\activate
   
   # On macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Project

#### Option 1: Run locally (step by step)

1. **Collect data from API**
   ```bash
   python src/collect_data.py
   ```
   This will:
   - Fetch exercise data from Wger API
   - Save raw data to `data/exercises.csv`

2. **Clean the data**
   ```bash
   python src/clean_data.py
   ```
   This will:
   - Load raw data
   - Handle missing values
   - Create new derived columns
   - Save cleaned data to `data/exercises_cleaned.csv`

3. **Generate visualizations**
   ```bash
   python src/visualize_data.py
   ```
   This will:
   - Create charts showing exercises per muscle group
   - Create charts showing exercises per equipment type
   - Save charts as PNG files in the `data/` folder

#### Option 2: Run in Google Colab

1. Upload the project files to Google Drive
2. Open the notebook in Google Colab
3. Install dependencies:
   ```python
   !pip install -r requirements.txt
   ```
4. Run the cells in the notebook

### Running the Jupyter Notebook

Open the analysis notebook for interactive exploration:

```bash
jupyter notebook notebooks/analysis.ipynb
```

## Example Output

### Data Collection

When you run `collect_data.py`, you'll see output like:

```
============================================================
WGER API EXERCISE COLLECTOR
============================================================

Step 1: Fetching exercise list from Wger API...
URL: https://wger.de/api/v2/exercisebaseinfo
Parameters: {'language': 2, 'limit': 100}

Total exercises available: 100
Found 100 exercises on first page
Processing exercise 0 of 100...
Processing exercise 10 of 100...
...

Successfully collected 100 exercises!

Data saved to: data/exercises.csv
Total rows: 100
Columns: ['exercise_id', 'name', 'category', 'primary_muscles', 'secondary_muscles', 'equipment']
```

### Generated Visualizations

The project creates these charts:
- `exercises_per_muscle_group.png` - Bar chart showing exercises per muscle group
- `exercises_per_equipment.png` - Bar chart showing exercises per equipment type
- `exercises_per_category.png` - Pie chart showing category distribution
- `top_muscles.png` - Top 15 most trained muscle groups

### Sample Insights

- **Most exercises target**: The muscles with the highest exercise count
- **Most common equipment**: Bodyweight (no equipment needed)
- **Largest category**: Abs, Arms, or Legs (varies by dataset)

## Troubleshooting

### API Connection Issues
- Check your internet connection
- The Wger API might be temporarily unavailable
- Try again later

### Missing Dependencies
- Make sure you installed all requirements: `pip install -r requirements.txt`
- Check Python version (3.7+ required)

### No Data Generated
- Run scripts in order: collect_data.py → clean_data.py → visualize_data.py

## Pushing to GitHub

Follow these steps to push your project to GitHub:

### Step 1: Initialize Git (if not already initialized)
```bash
git init
```

### Step 2: Configure Git (if first time)
```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

### Step 3: Create a .gitignore file
Already included in the project!

### Step 4: Stage all files
```bash
git add .
```

### Step 5: Create initial commit
```bash
git commit -m "Initial commit: Workout and Exercise Trends Analysis project"
```

### Step 6: Create a new repository on GitHub
1. Go to https://github.com
2. Click the "+" button → "New repository"
3. Name it: `fitness-api-project`
4. Don't initialize with README (we already have local files)
5. Click "Create repository"

### Step 7: Push to GitHub
```bash
git remote add origin https://github.com/YOUR_USERNAME/fitness-api-project.git
git branch -M main
git push -u origin main
```

### Step 8: Verify
- Refresh your GitHub repository page
- All files should now be visible!

## License

This project is for educational purposes. The exercise data is from the Wger API, which is open-source.

## Credits

- [Wger Workout API](https://wger.de) - Free exercise database
- [Python](https://www.python.org/) - Programming language
- [Pandas](https://pandas.pydata.org/) - Data analysis
- [Matplotlib](https://matplotlib.org/) - Visualization
