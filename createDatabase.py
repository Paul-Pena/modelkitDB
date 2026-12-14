import json
import subprocess
import time
from pathlib import Path
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure

# Path relative to mechaModels.py
COMPOSE_FILE = Path(__file__).with_name("docker-compose-mecha-mongo.yaml")
DATA_FILE = Path(__file__).with_name("mecha.json")

# Credentials/port defined in docker-compose-mecha-mongo.yaml
MONGO_URI = "mongodb://root:M0d3l%24ar3co0!@localhost:27017/?authSource=admin"
DB_NAME = "mecha"
COLLECTION_NAME = "modelkits"

# Start docker and create the MongoDB container
def start_container(compose_path: Path) -> None:
    subprocess.run(
        ["docker", "compose", "-f", str(compose_path), "up", "-d"],
        check=True,
    )

# Check if MongoDB was successfully created. 
# Polls MongoDB until the server responds with a ping. 
def wait_for_mongo(uri: str, timeout: int = 30) -> MongoClient:
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            client = MongoClient(uri, serverSelectionTimeoutMS=2000)
            client.admin.command("ping")
            return client
        except ConnectionFailure:
            time.sleep(1)
    raise TimeoutError("MongoDB container did not become ready in time.")

# Load mecha.json and inserts documents into MongoDB.
def import_json_data(client: MongoClient, json_path: Path) -> None:
    raw_text = json_path.read_text(encoding="utf-8").strip()

    try:
        # Standard JSON (single object or JSON array)
        records = json.loads(raw_text)
    except json.JSONDecodeError:
        # Fallback for NDJSON (one json object per line)
        records = [json.loads(line) for line in raw_text.splitlines() if line.strip()]
    
    db = client[DB_NAME]
    collection = db[COLLECTION_NAME]

    if isinstance(records, list):
        result = collection.insert_many(records)
        print(f"Inserted {len(result.inserted_ids)} documents into {DB_NAME}.{COLLECTION_NAME}.")
    else:
        result = collection.insert_one(records)
        print(f"Inserted 1 document (ID: {result.inserted_id}) into {DB_NAME}.{COLLECTION_NAME}.")

if __name__ == "__main__":
    start_container(COMPOSE_FILE)
    mongo_client = wait_for_mongo(MONGO_URI)
    try:
        import_json_data(mongo_client, DATA_FILE)
    finally:
        mongo_client.close()
