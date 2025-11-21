import pandas as pd
from fpdf import FPDF

# Read CSV
data = pd.read_csv("data.csv")
summary = data.describe()

# Create PDF object
pdf = FPDF()
pdf.add_page()
pdf.set_auto_page_break(auto=True, margin=15)

# ----------------------
# CODTECH Logo
# ----------------------
try:
    pdf.image("codtech_logo.png", 42, 35, 30)  # x=10, y=10, width=30
except:
    pass  # agar logo nahi mila toh skip

# ----------------------
# Title Box with Color
# ----------------------
pdf.set_fill_color(62, 152, 219)  # Blue
pdf.rect(0, 0, 210, 25, "F")     # Rectangle background

pdf.set_xy(0, 10)
pdf.set_font("Arial", "B", 18)
pdf.set_text_color(255, 255, 255)
pdf.cell(0, 10, "CODTECH Automated Data Analysis Report", ln=True, align="C")

pdf.ln(10)



pdf.set_font("Arial", size=12)
pdf.cell(0, 8, f"Total Rows: {len(data)}", ln=True)
pdf.cell(0, 8, f"Total Columns: {len(data.columns)}", ln=True)
pdf.ln(5)

# ----------------------
# Dataset Table
# ----------------------
pdf.set_font("Arial", "B", 14)
pdf.cell(0, 10, "Dataset Table:", ln=True)

col_width = 190 / len(data.columns)

# Table Header
pdf.set_fill_color(0, 123, 255)  # Blue
pdf.set_text_color(255, 255, 255)
pdf.set_font("Arial", "B", 11)

for col in data.columns:
    pdf.cell(col_width, 10, col, border=1, align='C', fill=True)
pdf.ln(10)

# Table Rows
pdf.set_text_color(0, 0, 0)
pdf.set_font("Arial", size=11)
alternate_color = False

for i, row in data.iterrows():
    if alternate_color:
        pdf.set_fill_color(230, 240, 255)  # Light blue row
        fill = True
    else:
        fill = False
    alternate_color = not alternate_color
    
    for col in data.columns:
        pdf.cell(col_width, 8, str(row[col]), border=1, align='C', fill=fill)
    pdf.ln(8)

pdf.ln(5)

# ----------------------
# Summary Statistics
# ----------------------
pdf.set_font("Arial", "B", 14)
pdf.set_text_color(30, 30, 80)
pdf.cell(0, 10, "Summary Statistics:", ln=True)

for col in summary.columns:
    # Sub-heading color
    pdf.set_fill_color(46, 204, 113)  # Green
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Arial", "B", 11)
    pdf.cell(0, 8, f"Statistics for {col}", ln=True, fill=True)

    pdf.set_text_color(0, 0, 0)
    pdf.set_font("Arial", size=10)
    
    for stat in summary.index:
        pdf.cell(0, 6, f"{stat}: {summary[col][stat]}", ln=True)
    pdf.ln(4)

# ----------------------
# Save PDF
# ----------------------
pdf.output("report.pdf")
print("Stylish Report Generated Successfully!")
