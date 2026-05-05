
import sys
import os

# Add current directory to path
sys.path.append(os.getcwd())

from processing import process_and_filter

# Define the path to CSV
csv_path = "imdb_top_1000.csv"

# Test Case 1: Default values
print("--- Test Case 1: Defaults ---")
try:
    result = process_and_filter(
        csv_path,
        genre_filter=["Tous"],
        rating_range=(1, 10),
        year_range=(1920, 2024),
        search_title=""
    )
    print("Result shape:", result.shape)
    # print(result.head())
except Exception as e:
    print("Error in Test Case 1:", e)
    import traceback
    traceback.print_exc()

# Test Case 2: Specific Genre (List)
print("\n--- Test Case 2: Action Genre ---")
try:
    result = process_and_filter(
        csv_path,
        genre_filter=["Action"],
        rating_range=(1, 10),
        year_range=(1920, 2024),
        search_title=""
    )
    print("Result shape:", result.shape)
except Exception as e:
    print("Error in Test Case 2:", e)
    import traceback
    traceback.print_exc()

# Test Case 3: Multiple Genres
print("\n--- Test Case 3: Action + Comedy ---")
try:
    result = process_and_filter(
        csv_path,
        genre_filter=["Action", "Comedy"],
        rating_range=(1, 10),
        year_range=(1920, 2024),
        search_title=""
    )
    print("Result shape:", result.shape)
except Exception as e:
    print("Error in Test Case 3:", e)
    import traceback
    traceback.print_exc()

# Test Case 4: Search Title
print("\n--- Test Case 4: Search Title 'Godfather' ---")
try:
    result = process_and_filter(
        csv_path,
        genre_filter=["Tous"],
        rating_range=(1, 10),
        year_range=(1920, 2024),
        search_title="Godfather"
    )
    print("Result shape:", result.shape)
except Exception as e:
    print("Error in Test Case 4:", e)
    import traceback
    traceback.print_exc()
