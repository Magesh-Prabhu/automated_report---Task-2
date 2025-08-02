# automated_report.py
import pandas as pd
from fpdf import FPDF

# --- Load data from CSV file ---
data = pd.read_csv("sample_data.csv")  # Make sure this file exists
# --- Simple data analysis ---
total_rows = len(data)
column_summary = data.describe(include='all')
# --- Create PDF report ---
pdf = FPDF()
pdf.add_page()
pdf.set_font("Arial", 'B', 16)
pdf.cell(0, 10, "Automated Data Report", ln=True, align='C')
pdf.set_font("Arial", '', 12)
pdf.ln(10)
pdf.cell(0, 10, f"Total Records: {total_rows}", ln=True)
pdf.ln(5)
pdf.set_font("Arial", 'B', 14)
pdf.cell(0, 10, "Column Statistics:", ln=True)
pdf.set_font("Arial", '', 10)
for col in column_summary.columns:
    pdf.cell(0, 8, f"Column: {col}", ln=True)
    for stat in column_summary.index:
        value = column_summary.loc[stat, col]
        pdf.cell(0, 8, f"   {stat}: {value}", ln=True)
    pdf.ln(2)

# --- Save PDF ---
pdf.output("data_report.pdf")
print("PDF Report generated as 'data_report.pdf'")
