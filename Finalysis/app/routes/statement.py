from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services import pdf_parser, sanitizer, expense_analyzer

router = APIRouter(prefix="/statement", tags=["Bank Statement"])

@router.post("/upload")
async def upload_statement(file: UploadFile = File(...)):
    """
    Uploads a bank statement PDF, extracts transactions,
    sanitizes sensitive data, and analyzes expenses.
    """
    # Validate file type
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported")

    try:
        # Step 1: Extract raw data from PDF
        raw_data = pdf_parser.extract_transactions(file.file)

        # Step 2: Sanitize sensitive info
        clean_data = sanitizer.remove_sensitive_info(raw_data)

        # Step 3: Analyze expenses
        insights = expense_analyzer.generate_insights(clean_data)

        return {
            "status": "success",
            "summary": insights["summary"],
            "top_categories": insights["top_categories"],
            "monthly_trends": insights["monthly_trends"]
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing file: {e}")