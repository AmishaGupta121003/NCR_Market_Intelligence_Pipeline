import pandas as pd
import numpy as np
import re
import os

def clean_raw_data():
    """
    Advanced ETL Pipeline for Data Sanitization and Normalization.
    Implements Regex-based standardization and multi-factor deduplication.
    """
    print("🧹 Activating Advanced Multi-Stage Data Sanitization...")

    # Load and consolidate regional data clusters
    raw_files = ["data/raw/raw_noida.csv", "data/raw/raw_faridabad.csv"]
    df_list = [pd.read_csv(f) for f in raw_files if os.path.exists(f)]
    
    if not df_list:
        print("⚠️ Extraction source missing. Aborting Clean Cycle.")
        return

    df = pd.concat(df_list, ignore_index=True)

    # Stage 1: Intelligent Missing Value Handling
    # Drop rows missing primary identifiers; fill secondary metadata
    df.dropna(subset=["Centre Name", "Phone Number"], inplace=True)
    df["Ratings"] = pd.to_numeric(df["Ratings"], errors='coerce').fillna(4.0)
    df["Official Website"] = df["Official Website"].fillna("Contact for Details")

    # Stage 2: String Normalization and Whitespace Sanitization
    # Removes non-breaking spaces and excessive internal whitespace
    for col in ["Centre Name", "Address", "Area"]:
        df[col] = df[col].astype(str).str.replace(r'\s+', ' ', regex=True).str.strip().str.title()

    # Stage 3: Regex Phone Number Standardization
    # Ensures uniform format (+91 XXXXX XXXXX) across diverse regional inputs
    def standardize_phone(phone):
        digits = re.sub(r'\D', '', str(phone))
        if len(digits) > 10:
            digits = digits[-10:]
        return f"+91 {digits[:5]} {digits[5:]}"
    
    df["Phone Number"] = df["Phone Number"].apply(standardize_phone)

    # Stage 4: Address Field Parsing & Sector Standardization
    # Consolidates diverse address naming conventions (e.g., 'Sec-18' to 'Sector 18')
    df["Address"] = df["Address"].str.replace(r'Sec[-\s]?(\d+)', r'Sector \1', regex=True, flags=re.IGNORECASE)

    # Stage 5: Multi-Factor Deduplication
    # Prioritizes entries with higher ratings during duplicate collisions
    df = df.sort_values(by="Ratings", ascending=False)
    
    # Check 1: Physical collision (Phone Number match)
    df.drop_duplicates(subset=["Phone Number"], keep="first", inplace=True)
    
    # Check 2: Semantic collision (Similar Name in same Area)
    df.drop_duplicates(subset=["Centre Name", "Area"], keep="first", inplace=True)

    # Stage 6: Outlier Filtering
    # Remove records with 'Garbage' names or test entries (length < 3)
    df = df[df["Centre Name"].str.len() > 3]
    df = df[df["Ratings"] <= 5.0]

    # Stage 7: Feature Enrichment (Market Positioning)
    # Binary classification for supply-side depth
    df["Is Premium"] = df["Ratings"].apply(lambda x: "Yes" if x >= 4.5 else "No")

    # Export sanitized Baseline
    os.makedirs("data/processed", exist_ok=True)
    df.to_csv("data/processed/clean_market_data.csv", index=False)
    print(f"💾 Sanitization Complete: {len(df)} High-Integrity Records Exported.")

if __name__ == "__main__":
    clean_raw_data()