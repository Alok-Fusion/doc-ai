import os
import pandas as pd

from src.ocr_engine import apply_ocr
from src.pdf_loader import load_pdf
from src.text_extractor import extract_words, extract_page_text
from src.page_classifier import PageClassifier
from src.schedule_extractor import (
    extract_schedule_from_pdf,
    extract_schedule_from_excel_or_csv,
    normalize_schedule
)
from src.tag_locator import locate_tags
from src.highlighter import highlight_matches
from src.exporter import export_json, export_excel
from src.config import OUTPUT_DIR

def run_pipeline(pdf_path, excel_schedule_path=None):
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    ocr_pdf = os.path.join(OUTPUT_DIR, "ocr.pdf")
    apply_ocr(pdf_path, ocr_pdf)

    doc = load_pdf(ocr_pdf)
    classifier = PageClassifier()

    # ---------- SCHEDULE EXTRACTION ----------
    if excel_schedule_path:
        schedule_df = extract_schedule_from_excel_or_csv(excel_schedule_path)
    else:
        schedule_df = extract_schedule_from_pdf(ocr_pdf)


    schedule_metadata = normalize_schedule(schedule_df)

    tag_store = {
        tag: {"metadata": meta, "locations": []}
        for tag, meta in schedule_metadata.items()
    }

    # ---------- PLAN TAG LOCATION ----------
    all_matches = []

    for i, page in enumerate(doc):
        text = extract_page_text(page)
        if not classifier.is_plan(text):
            continue

        matches = locate_tags(page, tag_store, i + 1)
        all_matches.extend(matches)

    # ---------- OUTPUT ----------
    highlight_matches(doc, all_matches)

    out_pdf = os.path.join(OUTPUT_DIR, "highlighted.pdf")
    out_json = os.path.join(OUTPUT_DIR, "results.json")
    out_excel = os.path.join(OUTPUT_DIR, "results.xlsx")

    doc.save(out_pdf)
    export_json(tag_store, out_json)
    export_excel(all_matches, out_excel)

    return out_pdf, out_json, out_excel
