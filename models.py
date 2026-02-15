"""
Pydantic models for request validation.
Code Current - Hackathon Registration API
"""

from pydantic import BaseModel, EmailStr, Field


# Model for POST /register request body
# Validates and structures incoming registration data
class RegistrationCreate(BaseModel):
    """Registration payload - only these 4 fields are stored in MongoDB."""

    name: str = Field(..., min_length=1, description="Participant full name")
    email: EmailStr = Field(..., description="Valid email address")
    college: str = Field(..., min_length=1, description="College or university name")
    phone: str = Field(..., min_length=10, description="Phone number with country code")
