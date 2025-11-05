from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import statement

#Initialize FASTAPI app
app = FastAPI(
    title="Finalysis",
    description="Financial Data Analysis & Insights API",
    version="1.0.0"
)

# Allow frontend or external clients to connect (for later use)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Change this later for security
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# Include routes
app.include_router(statement.router)

# Root endpoint
@app.get("/")
def read_root():
    return {"message": "Welcome to Finalysis API 🚀"}

# Health check endpoint
@app.get("/ping")
def ping():
    return {"status": "ok", "message": "Finalysis API is live!"}