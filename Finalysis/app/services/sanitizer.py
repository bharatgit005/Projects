import pandas as pd
import re

def remove_sensitive_info(df: pd.DataFrame) -> pd.DataFrame:
    """
    Cleans the parsed bank statement DataFrame by removing or masking
    sensitive personal and financial information such as:
    - Account numbers
    - Card numbers
    - IFSC codes
    - UPI IDs
    """

    try:
        # 🧩 Create a copy to avoid modifying original DataFrame
        df_clean = df.copy()

        # 🧩 Define regex patterns for sensitive data
        patterns = {
            "account": r"\b\d{9,18}\b",                    # 9–18 digit account numbers
            "card": r"\b(?:\d[ -]*?){13,16}\b",            # 13–16 digit card numbers
            "ifsc": r"\b[A-Z]{4}0[A-Z0-9]{6}\b",           # IFSC code
            "upi": r"\b[\w\.\-]+@[\w]+\b",                 # UPI handle
        }

        def mask_text(text: str) -> str:
            """Replace sensitive patterns with masked equivalents."""
            if not isinstance(text, str):
                return text

            text = re.sub(patterns["account"], "XXXXXX", text)
            text = re.sub(patterns["card"], "XXXX-XXXX-XXXX-XXXX", text)
            text = re.sub(patterns["ifsc"], "IFSC-XXXX", text)
            text = re.sub(patterns["upi"], "UPI-XXXX", text)
            return text

        # 🧩 Apply masking to all text columns
        for col in df_clean.select_dtypes(include=["object"]).columns:
            df_clean[col] = df_clean[col].astype(str).apply(mask_text)

        # 🧩 Optionally drop completely empty rows
        df_clean.dropna(how="all", inplace=True)

        return df_clean

    except Exception as e:
        raise Exception(f"Error sanitizing data: {e}")
