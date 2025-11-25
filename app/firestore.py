import os
from google.cloud import firestore

def get_client():
    # Connect to Firestore emulator
    os.environ["FIRESTORE_EMULATOR_HOST"] = os.getenv("FIRESTORE_EMULATOR_HOST", "localhost:8080")
    return firestore.Client(project=os.getenv("GOOGLE_CLOUD_PROJECT", "local-dev"))
