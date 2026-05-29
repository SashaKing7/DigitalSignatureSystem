import sqlite3
import subprocess
from datetime import datetime

filename = "test.txt"
signature = "test.txt.sig"

result = subprocess.run(
    ["gpg", "--verify", signature, filename],
    capture_output=True,
    text=True
)

status = "VALID"

if result.returncode != 0:
    status = "INVALID"

conn = sqlite3.connect("documents.db")
cursor = conn.cursor()

cursor.execute("""
INSERT INTO documents
(filename, signature_status, verify_date)
VALUES (?, ?, ?)
""", (
    filename,
    status,
    datetime.now().strftime("%Y-%m-%d %H:%M:%S")
))

conn.commit()
conn.close()

print("Статус подписи:", status)