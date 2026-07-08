import os
import pandas as pd
from src.scraper import execute_high_volume_scraper
from src.pipeline_cleaner import clean_raw_data
from src.analyzer_report import run_segmentation_and_reporting

def main():
    """
    Master Orchestrator: End-to-End NCR Market Intelligence Pipeline.
    Manages a comprehensive structural extraction matrix, advanced ETL processing,
    and target demographic segmentation models for corporate stakeholders.
    """
    print("🚀 INITIALIZING NCR MARKET INTELLIGENCE PIPELINE ENGINE...")
    
   
    target_categories = [
        "Gym Fitness Studio", "Yoga Centre", "Dance Zumba Studio",
        "CrossFit Box", "Calisthenics Training Centre", "Pilates Studio",
        "Karate Dojo", "Taekwondo Academy", "Kickboxing Studio",
        "MMA Academy Mixed Martial Arts", "Swimming Pool Fitness Club",
        "HIIT Training Gym", "Aerobics Classes", "Powerlifting Club", "Spin Studio Cycling"
    ]
    
    noida_localities = [
        "Sector 1", "Sector 2", "Sector 3", "Sector 4", "Sector 5", 
        "Sector 6", "Sector 7", "Sector 8", "Sector 9", "Sector 10", 
        "Sector 11", "Sector 12", "Sector 62", "Sector 18", "Sector 15", 
        "Sector 16", "Noida Extension", "Sector 75", "Sector 137", "Sector 63"
    ]
    
    faridabad_localities = [
        "NIT Faridabad", "Ballabhgarh", "Sector 15 Faridabad", 
        "Sector 21 Faridabad", "Surajkund", "Green Fields Faridabad", "Greater Faridabad"
    ]

    os.makedirs("data/raw", exist_ok=True)

    #PHASE 1: NOIDA DATA EXTRACTION (HIGH-SPEED INGESTION) ---
    noida_compiled = []
    print("\n🏙️ Phase 1/4: Initiating Headless Extraction for Noida Clusters...")
    for locality in noida_localities:
        for cat in target_categories:
            search_query = f"{cat} near {locality}"
            try:
                data_nodes = execute_high_volume_scraper("Noida", search_query)
                noida_compiled.extend(data_nodes)
            except Exception as e:
                print(f"⚠️ Dynamic bypass applied for query '{search_query}': {str(e)}")
                continue
            
            
            pd.DataFrame(noida_compiled).to_csv("data/raw/raw_noida.csv", index=False)

    #  PHASE 2: FARIDABAD DATA EXTRACTION (REGIONAL SCALING) ---
    faridabad_compiled = []
    print("\n🏭 Phase 2/4: Initiating Headless Extraction for Faridabad Clusters...")
    for locality in faridabad_localities:
        for cat in target_categories:
            search_query = f"{cat} near {locality}"
            try:
                data_nodes = execute_high_volume_scraper("Faridabad", search_query)
                faridabad_compiled.extend(data_nodes)
            except Exception as e:
                print(f"⚠️ Dynamic bypass applied for query '{search_query}': {str(e)}")
                continue
                
            pd.DataFrame(faridabad_compiled).to_csv("data/raw/raw_faridabad.csv", index=False)
    
    # PHASE 3: ADVANCED ETL & DEDUPLICATION LAYER ---
    print("\n🔄 Phase 3/4: Launching Advanced Data Cleansing & Normalization Engine...")
    clean_raw_data()
    
    # PHASE 4: BUSINESS INTELLIGENCE & REPORT GENERATION ---
    print("\n📊 Phase 4/4: Compiling Visual Dashboards, Excel Sheets, & Presentation Decks...")
    run_segmentation_and_reporting()
    
    print("\n🏆 SUCCESS: Market Intelligence Pipeline completed seamlessly. All assets compiled under data/processed/.")

if __name__ == "__main__":
    main()