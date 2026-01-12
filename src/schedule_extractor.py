import camelot
import pandas as pd
import os
import re

TAG_REGEX = re.compile(r"[A-Z]{1,5}\s*[-–—]?\s*\d+[A-Z]?")

def normalize_tag(tag: str) -> str:
    tag = tag.upper().strip()
    tag = tag.replace("–", "-").replace("—", "-")
    tag = tag.replace(" ", "")
    return tag

def _make_columns_unique(columns):
    seen = {}
    new_cols = []

    for col in columns:
        col = str(col).strip()
        if col in seen:
            seen[col] += 1
            new_cols.append(f"{col}_{seen[col]}")
        else:
            seen[col] = 0
            new_cols.append(col)

    return new_cols


def extract_schedule_from_pdf(pdf_path):
    tables = camelot.read_pdf(pdf_path, pages="all", flavor="lattice")
    cleaned_tables = []

    for t in tables:
        df = t.df.copy()

        # Drop empty columns
        df = df.dropna(axis=1, how="all")

        # First row as header
        df.columns = df.iloc[0]
        df = df.iloc[1:].reset_index(drop=True)

        # Make columns unique
        df.columns = _make_columns_unique(df.columns)

        # Drop empty rows
        df = df.dropna(how="all")

        cleaned_tables.append(df)

    if not cleaned_tables:
        return pd.DataFrame()

    combined = pd.concat(cleaned_tables, ignore_index=True, sort=False)
    return combined


def extract_schedule_from_excel_or_csv(path):
    ext = os.path.splitext(path)[1].lower()

    if ext == ".csv":
        df = pd.read_csv(path)
    elif ext in [".xlsx", ".xls"]:
        df = pd.read_excel(path)
    else:
        raise ValueError(f"Unsupported schedule file type: {ext}")

    return df


def _detect_tag_column(df):
    best_col = None
    best_count = 0

    for col in df.columns:
        count = 0
        for val in df[col].dropna().astype(str):
            matches = TAG_REGEX.findall(val.upper())
            count += len(matches)

        if count > best_count:
            best_count = count
            best_col = col

    return best_col

def normalize_schedule(df):
    if df.empty:
        return {}

    # Normalize column names
    df.columns = [str(c).strip().upper() for c in df.columns]

    # 1️⃣ Try direct column names first
    tag_cols = ["MARK", "TAG", "UNIT", "EQUIPMENT", "ID"]
    tag_col = next((c for c in tag_cols if c in df.columns), None)

    # 2️⃣ Fallback: auto-detect from content
    if tag_col is None:
        tag_col = _detect_tag_column(df)

    if tag_col is None:
        raise ValueError(
            "No TAG column detected from schedule content"
        )

    records = {}

    for _, row in df.iterrows():
        cell_text = str(row[tag_col])

        matches = TAG_REGEX.findall(cell_text.upper())
        for raw_tag in matches:
            tag = normalize_tag(raw_tag)
            records[tag] = row.to_dict()

    return records
