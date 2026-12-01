from pathlib import Path
from urllib.parse import quote_plus

from pymongo import MongoClient


def load_env_file(path):
    values = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        values[key.strip()] = value.strip().strip('"').strip("'")
    return values


env = load_env_file(Path(__file__).with_name("atlas-credentials.env"))
username = env["MONGODB_USERNAME"]
password = quote_plus(env["MONGODB_PASSWORD"])
uri = f"mongodb+srv://{username}:{password}@demo.04kv56y.mongodb.net/"

client = MongoClient(uri, serverSelectionTimeoutMS=10000)
try:
    client.admin.command("ping")
    print("Connected successfully")
finally:
    client.close()