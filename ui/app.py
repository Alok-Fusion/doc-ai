import streamlit as st
import sys
import os

# FIX IMPORT PATH
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.pipeline import run_pipeline

st.set_page_config(layout="wide")
st.title("🧠 AI Mechanical Schedule → Plan Tagging")

pdf = st.file_uploader("Upload Mechanical PDF", type=["pdf"])
excel = st.file_uploader(
    "Optional: Upload Schedule (Excel or CSV)",
    type=["xlsx", "xls", "csv"]
)

if pdf:
    with open("temp.pdf", "wb") as f:
        f.write(pdf.read())

    excel_path = None
    if excel:
        with open("temp.xlsx", "wb") as f:
            f.write(excel.read())
        excel_path = "temp.xlsx"

    if st.button("🚀 Run AI"):
        with st.spinner("Processing drawings..."):
            out_pdf, out_json, out_excel = run_pipeline("temp.pdf", excel_path)

        st.success("✅ Completed")

        st.download_button("⬇ Highlighted PDF", open(out_pdf, "rb"), "highlighted.pdf")
        st.download_button("⬇ JSON", open(out_json, "rb"), "results.json")
        st.download_button("⬇ Excel", open(out_excel, "rb"), "results.xlsx")
