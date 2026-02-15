

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime, timezone

from models import RegistrationCreate
from database import get_registrations_collection

# Create FastAPI app instance
app = FastAPI(
    title="Code Current API",
    description="Registration API for Code Current Hackathon",
    version="1.0.0",
)

# Enable CORS so React frontend (different port) can call this API
# Allow localhost:5173 (Vite default) and 3000
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",  # Vite dev server
        "http://localhost:3000",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],  # Allow GET, POST, etc.
    allow_headers=["*"],
)


@app.get("/")
def root():
    """Health check / root endpoint."""
    return {"message": "Code Current API is running"}


@app.post("/register")
def register(data: RegistrationCreate):
    """
    Accept registration form data and store in MongoDB.
    Expects: name, email, college, phone
    """
    # Convert Pydantic model to dict for MongoDB
    doc = data.model_dump()

    # Add timestamp for record-keeping
    doc["created_at"] = datetime.now(timezone.utc)

    # Get registrations collection and insert
    collection = get_registrations_collection()
    result = collection.insert_one(doc)

    # Return success with inserted ID
    return {
        "success": True,
        "message": "Registration successful",
        "id": str(result.inserted_id),
    }
