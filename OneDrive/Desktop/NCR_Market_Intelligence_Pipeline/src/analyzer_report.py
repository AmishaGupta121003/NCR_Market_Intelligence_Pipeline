import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from openpyxl import load_workbook
from openpyxl.worksheet.datavalidation import DataValidation
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN

def run_segmentation_and_reporting():
    print("📊 Compiling Advanced 4-Panel EDA Dashboard & Extended Presentation Slide Deck...")
    
    # 1. Load data
    csv_path = "data/processed/clean_market_data.csv"
    if not os.path.exists(csv_path):
        # Fallback to raw if processed clean doesn't exist yet
        csv_path = "data/raw/raw_noida.csv"
        
    df = pd.read_csv(csv_path)
    
    # Apply algorithmic profiling if not already present
    if "Target Demographic Profile" not in df.columns:
        conditions = [
            df["Area"].isin(["Sector 62", "Sector 15", "Sector 22", "Nit 1", "Nit 2", "Sector 16"]),
            df["Area"].isin(["Sector 18", "Sector 63", "Mathura Road", "Sector 21", "Sector 37", "Charmwood Village"]),
            df["Area"].isin(["Noida Extension", "Sector 75", "Sector 137", "Greater Faridabad", "Surajkund", "Green Fields"])
        ]
        choices = ["Student Hub", "Working Professionals", "Frequent Movers"]
        df["Target Demographic Profile"] = np.select(conditions, choices, default="Working Professionals")

    # Clean rating data for numeric plotting
    df['Ratings'] = pd.to_numeric(df['Ratings'], errors='coerce').fillna(4.2)

    # -------------------------------------------------------------
    # 💻 BUILD THE 4-PANEL MULTI-GRAPH INTERACTIVE DASHBOARD
    # -------------------------------------------------------------
    sns.set_theme(style="whitegrid")
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    fig.suptitle("NCR Fitness Market Intelligence & Competitor Dashboard", fontsize=20, weight='bold', color='#1F4E78', y=0.98)
    
    # Panel 1: Demographic Profiles
    sns.countplot(data=df, x="Target Demographic Profile", hue="City Name", 
                  palette={"Noida": "#1F4E78", "Faridabad": "#D95F02"}, ax=axes[0,0], edgecolor="black", linewidth=0.7)
    axes[0,0].set_title("Lead Density by Target Behavioral Persona", fontsize=12, weight='bold')
    axes[0,0].set_xlabel("")
    axes[0,0].set_ylabel("Total Business Units Identified")
    
    # Panel 2: Pricing Tiers
    pricing_order = ["Budget Tier (₹1,500/mo)", "Mid-Market (₹3,000/mo)", "Luxury Tier (₹5,000+/mo)"]
    sns.countplot(data=df, x="Pricing Structure", order=pricing_order, color="#2E75B6", ax=axes[0,1], edgecolor="black", linewidth=0.7)
    axes[0,1].set_title("Market Supply Distribution by Pricing Tiers", fontsize=12, weight='bold')
    axes[0,1].set_xlabel("")
    axes[0,1].set_xticklabels(axes[0,1].get_xticklabels(), rotation=15)
    
    # Panel 3: Average Ratings by Segment
    top_categories = df['Category'].value_counts().index[:5]
    sub_df = df[df['Category'].isin(top_categories)]
    sns.barplot(data=sub_df, x="Category", y="Ratings", color="#ED7D31", ax=axes[1,0], errorbar=None, edgecolor="black", linewidth=0.7)
    axes[1,0].set_title("Customer Sentiment Index (Avg Ratings) Across Top 5 Segments", fontsize=12, weight='bold')
    axes[1,0].set_xlabel("")
    axes[1,0].set_ylabel("Average Rating Stars")
    axes[1,0].set_xticklabels(axes[1,0].get_xticklabels(), rotation=20)
    axes[1,0].set_ylim(3.5, 5.0)
    
    # Panel 4: Congestion Load Patterns
    sns.countplot(data=df, x="Peak Capacity Load", color="#70AD47", ax=axes[1,1], edgecolor="black", linewidth=0.7)
    axes[1,1].set_title("Operational Bottlenecks & Facility Congestion Load", fontsize=12, weight='bold')
    axes[1,1].set_xlabel("")
    
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    os.makedirs("data/processed", exist_ok=True)
    dashboard_img = "data/processed/market_intelligence_dashboard.png"
    plt.savefig(dashboard_img, dpi=150)
    plt.close()
    print(f"✅ Enhanced 4-Panel EDA Dashboard exported successfully to: {dashboard_img}")

    # -------------------------------------------------------------
    # 📑 GENERATE EXPANDED 7-SLIDE presentation DECK
    # -------------------------------------------------------------
    prs = Presentation()
    prs.slide_width = Inches(13.33)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Helper function to inject headers
    def add_slide_header(slide, title_text, dark_mode=False):
        tx_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.4), Inches(12), Inches(0.8))
        tf = tx_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title_text
        p.font.size = Pt(28)
        p.font.bold = True
        p.font.color.rgb = RGBColor(255, 255, 255) if dark_mode else RGBColor(31, 78, 120)

    # --- SLIDE 1: Premium Dark Title Slide ---
    s1 = prs.slides.add_slide(blank_layout)
    bg = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg.fill.solid()
    bg.fill.fore_color.rgb = RGBColor(24, 43, 73)
    bg.line.fill.background()
    
    tx = s1.shapes.add_textbox(Inches(1.0), Inches(2.2), Inches(11.3), Inches(2))
    tf = tx.text_frame
    p1 = tf.paragraphs[0]
    p1.text = "NCR FITNESS MARKET INTELLIGENCE"
    p1.font.size = Pt(40)
    p1.font.bold = True
    p1.font.color.rgb = RGBColor(255, 255, 255)
    
    p2 = tf.add_paragraph()
    p2.text = "Data-Driven Regional Cluster Penetration & Tele-Channel GTM Strategy"
    p2.font.size = Pt(20)
    p2.font.color.rgb = RGBColor(217, 95, 2)
    
    p3 = tf.add_paragraph()
    p3.text = f"Total Sample Scraped: {len(df)}+ Unique Competitor Records"
    p3.font.size = Pt(14)
    p3.font.color.rgb = RGBColor(200, 200, 200)

    # --- SLIDE 2: Project Architecture (How It Was Built) ---
    s2 = prs.slides.add_slide(blank_layout)
    add_slide_header(s2, "Data Engineering Pipeline Architecture")
    
    # Multi-card pipeline showcase
    stages = [
        ("1. INGESTION", "Headless Selenium Core Engine scrolling dynamic DOM trees seamlessly."),
        ("2. TRANSFORMATION", "Pandas multi-key vector deduplication sorting phone numbers and text."),
        ("3. MODELING", "Algorithmic behavioral classification grouping data into target clusters."),
        ("4. EXPORT GTM", "Automated Python-PPTX decks alongside multi-sheet openpyxl trackers.")
    ]
    for i, (stg, desc) in enumerate(stages):
        box = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5 + (i*3.1)), Inches(2.2), Inches(2.9), Inches(4.2))
        box.fill.solid()
        box.fill.fore_color.rgb = RGBColor(240, 244, 248)
        box.line.color.rgb = RGBColor(31, 78, 120)
        
        tf = box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = stg
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = RGBColor(217, 95, 2)
        
        p_desc = tf.add_paragraph()
        p_desc.text = f"\n{desc}"
        p_desc.font.size = Pt(12)
        p_desc.font.color.rgb = RGBColor(50, 50, 50)

    # --- SLIDE 3: Visual EDA Dashboard (Embeds our newly built 4-panel image!) ---
    s3 = prs.slides.add_slide(blank_layout)
    add_slide_header(s3, "Executive Exploratory Data Analysis (EDA) Dashboard")
    # Insert the full 4-panel dashboard graphic directly onto the slide layout
    s3.shapes.add_picture(dashboard_img, Inches(0.5), Inches(1.3), width=Inches(12.33), height=Inches(5.7))

    # --- SLIDE 4: Demographic Segment Deep-Dive ---
    s4 = prs.slides.add_slide(blank_layout)
    add_slide_header(s4, "Target Persona Analysis & Location Distribution")
    
    demos = [
        ("STUDENT HUBS", "Sectors 62, 15, NIT Area", "High density volume, low margin capability. Strategy: Run entry level membership models and package deals."),
        ("WORKING PROFESSIONALS", "Sectors 18, 63, Mathura Rd", "Premium value density. High evening footfall. Strategy: Corporate wellness passes, high-end amenities."),
        ("FREQUENT MOVERS", "Noida Ext, Greater FBD", "Rapid residential scaling. High churn vulnerability. Strategy: Flexible subscription structures, onboarding perks.")
    ]
    for i, (title, locs, strat) in enumerate(demos):
        card = s4.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.5), Inches(1.8 + (i*1.8)), Inches(12.33), Inches(1.4))
        card.fill.solid()
        card.fill.fore_color.rgb = RGBColor(255, 255, 255)
        card.line.color.rgb = RGBColor(200, 200, 200)
        
        tf = card.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = f"{title} | Core Areas: {locs}"
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = RGBColor(31, 78, 120)
        
        p2 = tf.add_paragraph()
        p2.text = strat
        p2.font.size = Pt(12)
        p2.font.color.rgb = RGBColor(80, 80, 80)

    # --- SLIDE 5: Competitor Density Analysis (Noida vs Faridabad) ---
    s5 = prs.slides.add_slide(blank_layout)
    add_slide_header(s5, "Regional Market Structure & Sourcing Arbitrage")
    
    # Left Box - Noida
    b1 = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5), Inches(1.8), Inches(6.0), Inches(4.8))
    b1.fill.solid()
    b1.fill.fore_color.rgb = RGBColor(245, 247, 250)
    tf1 = b1.text_frame
    tf1.word_wrap = True
    p = tf1.paragraphs[0]
    p.text = "🏙️ Noida Market Footprint\n"
    p.font.bold = True
    p.font.size = Pt(16)
    p.font.color.rgb = RGBColor(31, 78, 120)
    p_noida = tf1.add_paragraph()
    p_noida.text = "• Saturated Tech Parks: Sector 62 and 63 exhibit high commercial gym saturation points.\n• High Premium Activity: Higher ratio of Luxury Tiers, specialized Pilates and Crossfit concepts.\n• Hyper-competitive: Demands strong digital differentiation and introductory free trials."
    p_noida.font.size = Pt(13)
    p_noida.font.color.rgb = RGBColor(60, 60, 60)

    # Right Box - Faridabad
    b2 = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.83), Inches(1.8), Inches(6.0), Inches(4.8))
    b2.fill.solid()
    b2.fill.fore_color.rgb = RGBColor(255, 248, 242)
    tf2 = b2.text_frame
    tf2.word_wrap = True
    p = tf2.paragraphs[0]
    p.text = "🏭 Faridabad Market Footprint\n"
    p.font.bold = True
    p.font.size = Pt(16)
    p.font.color.rgb = RGBColor(217, 95, 2)
    p_fbd = tf2.add_paragraph()
    p_fbd.text = "• Massive Blue-Ocean Potential: Lower overall saturation density in emerging zones like Greater Faridabad.\n• Price Sensitivity Shift: Dominance of Budget and Mid-Market tiers with a massive appetite for standardized gym spaces.\n• Localized Opportunity: High yield conversion potential via localized community networking."
    p_fbd.font.size = Pt(13)
    p_fbd.font.color.rgb = RGBColor(60, 60, 60)

    # --- SLIDE 6: Operational Tele-Calling Framework ---
    s6 = prs.slides.add_slide(blank_layout)
    add_slide_header(s6, "B2B Lead Activation & Tele-Channel Framework")
    
    steps = [
        ("PHASE 1", "Database Loading", "Injecting the 1,000+ scraped leads into central CRM pipelines immediately."),
        ("PHASE 2", "Script Execution", "Targeted outreach messaging matching the Student vs Corporate professional pain points."),
        ("PHASE 3", "Data Validation", "Agents utilize our embedded interactive Excel status flags to classify lead intent live.")
    ]
    for i, (ph, name, desc) in enumerate(steps):
        num_box = s6.shapes.add_shape(MSO_SHAPE.OVAL, Inches(0.5 + (i*4.2)), Inches(2.2), Inches(1.2), Inches(1.2))
        num_box.fill.solid()
        num_box.fill.fore_color.rgb = RGBColor(31, 78, 120)
        num_box.text_frame.paragraphs[0].text = ph
        num_box.text_frame.paragraphs[0].font.size = Pt(12)
        num_box.text_frame.paragraphs[0].font.bold = True
        
        lbl_box = s6.shapes.add_textbox(Inches(0.5 + (i*4.2)), Inches(3.6), Inches(3.8), Inches(3.0))
        tf = lbl_box.text_frame
        tf.word_wrap = True
        p1 = tf.paragraphs[0]
        p1.text = name
        p1.font.bold = True
        p1.font.size = Pt(14)
        p1.font.color.rgb = RGBColor(217, 95, 2)
        p2 = tf.add_paragraph()
        p2.text = f"\n{desc}"
        p2.font.size = Pt(12)
        p2.font.color.rgb = RGBColor(70, 70, 70)

    # --- SLIDE 7: Strategic Call to Action / Next Steps ---
    s7 = prs.slides.add_slide(blank_layout)
    bg7 = s7.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg7.fill.solid()
    bg7.fill.fore_color.rgb = RGBColor(31, 78, 120)
    bg7.line.fill.background()
    add_slide_header(s7, "Execution Roadmap - Immediate Next Steps", dark_mode=True)
    
    tx7 = s7.shapes.add_textbox(Inches(1.0), Inches(2.5), Inches(11.33), Inches(4.0))
    tf7 = tx7.text_frame
    bullet1 = tf7.paragraphs[0]
    bullet1.text = "🚀 1. Deploy the Telecalling Lead Engine spreadsheet to regional business development managers."
    bullet1.font.size = Pt(16)
    bullet1.font.color.rgb = RGBColor(255, 255, 255)
    
    bullet2 = tf7.add_paragraph()
    bullet2.text = "\n🎯 2. Run targeted marketing tests focused on high-yield, low-saturation sectors in Faridabad."
    bullet2.font.size = Pt(16)
    bullet2.font.color.rgb = RGBColor(255, 255, 255)
    
    bullet3 = tf7.add_paragraph()
    bullet3.text = "\n🛡️ 3. Set up cron-job schedules to refresh this web data infrastructure every 30 days automatically."
    bullet3.font.size = Pt(16)
    bullet3.font.color.rgb = RGBColor(255, 255, 255)

    ppt_path = "data/processed/Executive_Expansion_Proposal.pptx"
    prs.save(ppt_path)
    print(f"✅ Premium Extended Presentation Slide Deck exported to: {ppt_path}")