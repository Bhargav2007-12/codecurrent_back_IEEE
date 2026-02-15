"""
MongoDB connection and database helpers.
Code Current - Hackathon Registration API
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from pymongo import MongoClient  # type: ignore

if TYPE_CHECKING:
    from pymongo.database import Database  # type: ignore
    from pymongo.collection import Collection  # type: ignore

# MongoDB connection string - change for production
# Default: local MongoDB at localhost:27017
MONGO_URI = "mongodb://localhost:27017"

# Database name
DB_NAME = "code_current"

# Collection for registrations
COLLECTION_NAME = "registrations"

# Global client - reused across requests
_client: MongoClient | None = None


def get_database() -> Database:
    """
    Returns MongoDB database instance.
    Uses singleton pattern - same connection reused for all requests.
    """
    global _client
    if _client is None:
        # Create new client on first call
        _client = MongoClient(MONGO_URI)
    return _client[DB_NAME]


def get_registrations_collection() -> Collection:
    """
    Returns the 'registrations' collection.
    All registration documents are stored here.
    """
    db = get_database()
    return db[COLLECTION_NAME]
