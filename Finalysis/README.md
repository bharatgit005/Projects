We are building Finalysis, a secure, privacy-first web app that:

Lets users upload their bank PDF statements

Extracts and sanitizes sensitive data (like account numbers)

Analyzes expenses and spending insights (monthly trends, categories, savings patterns)

All securely on-device or server-side, with no data exposed to the internet 🔒

We already have your base FastAPI app running — that’s your backend foundation.

Next, we’ll start adding the bank-statement analysis pipeline, step by step.

Here’s the roadmap for what’s next:
Directory structure
---------------------------------
finalysis/
├── app/
│   ├── main.py
│   ├── routes/
│   │   └── statement.py
│   ├── services/
│   │   ├── pdf_parser.py
│   │   ├── sanitizer.py
│   │   └── expense_analyzer.py
│   └── __init__.py
├── requirements.txt
└── README.md

Step 1 → Create /routes/statement.py
→ Handles PDF upload and calls service modules.

Step 2 → /services/pdf_parser.py
→ Uses pdfplumber to read bank statements and extract transactions.

Step 3 → /services/sanitizer.py
→ Removes sensitive info like account number, IFSC, card numbers.

Step 4 → /services/expense_analyzer.py
→ Categorizes expenses, summarizes totals, trends, and top spending areas.


