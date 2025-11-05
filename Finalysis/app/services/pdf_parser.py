import pdfplumber
import io
import pandas as pd
import re

def extract_transactions(file_stream: io.BytesIO):
    """
    HDFC-style parser: handles tables where each table cell may contain multiple
    newline-separated values. Reconstructs rows by zipping column-wise lists.
    Returns a clean DataFrame with columns:
      date, narration, chq_ref_no, value_dt, withdrawal_amt, deposit_amt, closing_balance
    """

    try:
        all_rows = []

        with pdfplumber.open(file_stream) as pdf:
            for page_no, page in enumerate(pdf.pages, start=1):
                tables = page.extract_tables()
                if not tables:
                    continue

                for table in tables:
                    if not table or len(table) < 2:
                        continue

                    headers = [h.strip() for h in table[0]]
                    # Normalize header names
                    headers_norm = [h.lower().replace(".", "").replace(" ", "_") for h in headers]

                    # Each following "cell" in table[1:] may itself be a column with \n-separated entries.
                    # The typical pdfplumber table for this PDF gives one row, where each element contains newlines.
                    # So we take the first data row (table[1]) and split each column's string by newline.
                    data_row = table[1]

                    # If table has more than one row, take all rows after header and join with '\n' per column
                    if len(table) > 2:
                        # Merge multi-row table into column strings
                        cols = []
                        ncols = len(headers_norm)
                        for col_idx in range(ncols):
                            pieces = []
                            for r in table[1:]:
                                cell = r[col_idx] if col_idx < len(r) and r[col_idx] is not None else ""
                                pieces.append(str(cell))
                            cols.append("\n".join(pieces))
                    else:
                        cols = [str(c) if c is not None else "" for c in data_row]

                    # Split each column into list by newline and strip
                    col_lists = [ [cell.strip() for cell in col.split("\n") if cell.strip()!=''] for col in cols ]

                    # Determine max rows
                    max_rows = max((len(lst) for lst in col_lists), default=0)
                    if max_rows == 0:
                        continue

                    # Pad shorter columns with empty strings
                    for lst in col_lists:
                        if len(lst) < max_rows:
                            lst.extend([""] * (max_rows - len(lst)))

                    # Reconstruct rows by index
                    for i in range(max_rows):
                        row = {}
                        for h, lst in zip(headers_norm, col_lists):
                            row[h] = lst[i]
                        all_rows.append(row)

        if not all_rows:
            raise ValueError("No transactions detected. Check if PDF is text-based and contains the expected table.")

        df = pd.DataFrame(all_rows)

        # Normalize column names mapping common variants
        df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
        rename_map = {
            "chq_/ref_no": "chq_ref_no",
            "chq/ref_no": "chq_ref_no",
            "value_dt": "value_dt",
            "withdrawalamt": "withdrawal_amt",
            "withdrawal_amt": "withdrawal_amt",
            "withdrawals": "withdrawal_amt",
            "depositamt": "deposit_amt",
            "deposit_amt": "deposit_amt",
            "closingbalance": "closing_balance",
            "closing_balance": "closing_balance",
            "narration": "narration",
            "date": "date"
        }
        # rename only keys present
        df.rename(columns={k:v for k,v in rename_map.items() if k in df.columns}, inplace=True)

        # If column names are slightly off (e.g., merged without underscores), try fuzzy fixes
        # e.g. 'withdrawalamt' -> 'withdrawal_amt'
        for col in list(df.columns):
            low = col.replace(".", "").replace(" ", "").lower()
            if low in rename_map and rename_map[low] not in df.columns:
                df.rename(columns={col: rename_map[low]}, inplace=True)

        # Ensure expected numeric columns exist
        for col in ["withdrawal_amt", "deposit_amt", "closing_balance"]:
            if col not in df.columns:
                df[col] = "0"

        # Clean numeric values and convert
        def clean_num(x):
            if x is None:
                return 0.0
            s = str(x).replace(",", "").replace("Rs.", "").replace("INR", "").strip()
            # remove any stray non-digit except dot and minus
            s = re.sub(r"[^\d\.\-]", "", s)
            if s == "" or s == "-":
                return 0.0
            try:
                return float(s)
            except:
                return 0.0

        for col in ["withdrawal_amt", "deposit_amt", "closing_balance"]:
            df[col] = df[col].apply(clean_num)

        # Normalize date format (try dd/mm/yy or dd/mm/yyyy)
        def parse_date(s):
            if not isinstance(s, str):
                return pd.NaT
            s = s.strip()
            for fmt in ("%d/%m/%y", "%d/%m/%Y", "%d-%m-%y", "%d-%m-%Y"):
                try:
                    return pd.to_datetime(s, format=fmt, dayfirst=True)
                except:
                    pass
            # fallback: pandas parser
            try:
                return pd.to_datetime(s, dayfirst=True, errors='coerce')
            except:
                return pd.NaT

        if "date" in df.columns:
            df["date"] = df["date"].apply(parse_date)
        else:
            df["date"] = pd.NaT

        # Drop rows that don't have meaningful data (no date and zero amounts)
        df = df[~((df["date"].isna()) & (df["withdrawal_amt"] == 0) & (df["deposit_amt"] == 0))].copy()

        # Reset index and return
        df.reset_index(drop=True, inplace=True)
        return df

    except Exception as e:
        raise Exception(f"Failed to parse PDF: {e}")
