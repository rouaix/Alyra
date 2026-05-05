
import sys
import os

# Add current directory to path
sys.path.append(os.getcwd())

from processing import process_and_filter

csv_path = "imdb_top_1000.csv"

# Test Case 5: Regex Chars in Search
print("\n--- Test Case 5: Regex Chars '(' ---")
try:
    result = process_and_filter(
        csv_path,
        genre_filter=["Tous"],
        rating_range=(1, 10),
        year_range=(1920, 2024),
        search_title="Batman ("
    )
    print("Result shape:", result.shape)
    print("Result head:", result.head())
except Exception as e:
    print("UNCAUGHT Error in Test Case 5:", e)

