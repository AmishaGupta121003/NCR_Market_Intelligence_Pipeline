import pandas as pd
import os
from src.scraper import execute_high_volume_scraper
from src.pipeline_cleaner import clean_raw_data
from src.analyzer_report import run_segmentation_and_reporting

def main():
    print("🧪 INITIATING PREMIUM PIPELINE LIGHTWEIGHT TRIAL...")
    
    # Restrict to a single criteria combination for validation speed
    test_categories = ["Gym Fitness Studio"]
    noida_localities = ["Sector 62"]
    faridabad_localities = ["Sector 15 Faridabad"]

    # --- QUICK TRIAL SCAN: NOIDA ---
    noida_compiled = []
    print("🏙️ Trial Ingestion: Noida Sector 62...")
    for locality in noida_localities:
        for cat in test_categories:
            search_query = f"{cat} near {locality}"
            data_nodes = execute_high_volume_scraper("Noida", search_query)
            # Take only the first 3 entries for high-speed trial execution
            noida_compiled.extend(data_nodes[:3]) 
            
    os.makedirs("data/raw", exist_ok=True)
    pd.DataFrame(noida_compiled).to_csv("data/raw/raw_noida.csv", index=False)

    # --- QUICK TRIAL SCAN: FARIDABAD ---
    faridabad_compiled = []
    print("🏭 Trial Ingestion: Faridabad Sector 15...")
    for locality in faridabad_localities:
        for cat in test_categories:
            search_query = f"{cat} near {locality}"
            data_nodes = execute_high_volume_scraper("Faridabad", search_query)
            faridabad_compiled.extend(data_nodes[:3])
            
    pd.DataFrame(faridabad_compiled).to_csv("data/raw/raw_faridabad.csv", index=False)
    
    print("\n🔄 Step 1 Complete. Processing Downstream Components...")
    
    # Step 2: Trigger the isolated data cleaner
    clean_raw_data()
    
    # Step 3: Trigger reporting, Seaborn charting, and presentation compilers
    run_segmentation_and_reporting()
    
    print("\n🏆 PREMIUM TRIAL WORKFLOW COMPLETELY SUCCESSFUL!")

if __name__ == "__main__":
    main()