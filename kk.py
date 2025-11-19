import os
import pickle

def insecure_code():
    # 1️⃣ COMMAND INJECTION (unsanitized user input passed to shell)
    cmd = input("Enter a command to list files: ")
    os.system("ls " + cmd)   # ⚠️ extremely unsafe

    # 2️⃣ SQL INJECTION (string concatenation in queries)
    import sqlite3
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    username = input("Enter username: ")
    query = "SELECT * FROM users WHERE name = '" + username + "'"  # ⚠️ vulnerable
    cursor.execute(query)  # dangerous
    print("Query result:", cursor.fetchall())

    # 3️⃣ INSECURE DESERIALIZATION (pickle loading untrusted data)
    file_name = input("Enter file to load (pickle): ")
    with open(file_name, "rb") as f:
        data = pickle.load(f)   # ⚠️ pickle can execute arbitrary code
    print("Loaded:", data)

    # 4️⃣ HARD-CODED CREDENTIALS
    API_KEY = "12345-SECRET-KEY"  # ⚠️ never hard-code secrets
    print("Using API key:", API_KEY)

    conn.close()

insecure_code()
