from src.importer import load_netflix_data

def main():
    data_path = "data/netflix_titles.csv"
    library = load_netflix_data(data_path)
    
    print(f"--- Netflix Data Insights ---")
    
    # 1. Show the top 3 (You already did this!)
    genre_stats = library.get_genre_counts()
    print("Top 3 Genres:")
    for genre, count in list(genre_stats.items())[:3]:
        print(f" - {genre}: {count}")

    # 2. Export the full report
    # We'll save it in the root folder so it's easy to find
    library.export_genre_report("genre_report.csv")

if __name__ == "__main__":
    main()