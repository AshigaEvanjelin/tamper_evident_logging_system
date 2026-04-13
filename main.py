import hashlib
import datetime
import json

# 🔐 Password hashing
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Dummy users (hashed)
users = {
    "Ashiga": hash_password("1234"),
    "Evanjelin": hash_password("abcd")
}

logs = []
prev_hash = "0"
failed_attempts = {}


# 🔐 Generate hash
def generate_hash(data):
    return hashlib.sha256(data.encode()).hexdigest()


# ➕ Create log
def create_log(event, description, prev_hash):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    content = event + description + timestamp + prev_hash
    curr_hash = generate_hash(content)

    return {
        "log_id": len(logs) + 1,
        "timestamp": timestamp,
        "event": event,
        "description": description,
        "prev_hash": prev_hash,
        "curr_hash": curr_hash
    }


# 📌 Append log
def append_log(event, description):
    global prev_hash
    log = create_log(event, description, prev_hash)
    logs.append(log)
    prev_hash = log["curr_hash"]

    print("\n🔗 Log Created:")
    print("ID:", log["log_id"], "| Event:", log["event"])


# 💾 Save
def save_logs():
    with open("logs.json", "w") as f:
        json.dump(logs, f, indent=4)


# 📂 Load
def load_logs():
    global logs, prev_hash
    try:
        with open("logs.json", "r") as f:
            logs = json.load(f)
            if logs:
                prev_hash = logs[-1]["curr_hash"]
    except:
        logs = []


# 🔐 Login system
def login():
    username = input("Username: ")
    password = input("Password: ")

    if username not in failed_attempts:
        failed_attempts[username] = 0

    if username in users and users[username] == hash_password(password):
        print("✅ Login Success")
        append_log("LOGIN_SUCCESS", f"{username} logged in")
        failed_attempts[username] = 0
    else:
        print("❌ Login Failed")
        append_log("LOGIN_FAILED", f"{username} failed login")

        failed_attempts[username] += 1
        if failed_attempts[username] >= 3:
            print("🚨 ALERT: Too many failed attempts!")
            append_log("SECURITY_ALERT", f"{username} multiple failed logins")

    save_logs()


# 🔍 Verify logs
def verify_logs():
    print("\n🔍 Verifying logs...\n")

    for i in range(len(logs)):

        log = logs[i]

        # First log check
        if i == 0 and log["prev_hash"] != "0":
            print("❌ First log corrupted")
            return

        # Recalculate hash
        content = log["event"] + log["description"] + log["timestamp"] + log["prev_hash"]
        recalculated = generate_hash(content)

        if log["curr_hash"] != recalculated:
            print(f"❌ Data tampered at log {i}")
            return

        if i > 0:
            if log["prev_hash"] != logs[i-1]["curr_hash"]:
                print(f"❌ Chain broken at log {i}")
                return

            if log["log_id"] != logs[i-1]["log_id"] + 1:
                print(f"❌ Log ID issue at log {i}")
                return

        print(f"✅ Log {i} OK")

    print("🎉 Logs are secure!")


# 📊 Show logs
def show_logs():
    for log in logs:
        print("\n--- LOG ---")
        for k, v in log.items():
            print(f"{k}: {v}")


# 🔍 Search logs
def search_logs():
    keyword = input("Enter keyword: ").lower()

    found = False
    for log in logs:
        if keyword in log["description"].lower():
            print("\nFOUND:", log)
            found = True

    if not found:
        print("No matching logs")


# 📊 Summary
def show_summary():
    success = sum(1 for l in logs if l["event"] == "LOGIN_SUCCESS")
    failed = sum(1 for l in logs if l["event"] == "LOGIN_FAILED")

    print("\n📊 SUMMARY")
    print("Success:", success)
    print("Failed:", failed)


# 📁 Export
def export_logs():
    with open("exported_logs.txt", "w") as f:
        for log in logs:
            f.write(str(log) + "\n")

    print("📁 Logs exported!")


# 🎮 Menu
def menu():
    load_logs()

    while True:
        print("\n" + "="*40)
        print("🔐 SECURE LOGGING SYSTEM")
        print("="*40)
        print("1. Login")
        print("2. Verify Logs")
        print("3. Show Logs")
        print("4. Search Logs")
        print("5. Summary")
        print("6. Export Logs")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            login()
        elif choice == "2":
            verify_logs()
        elif choice == "3":
            show_logs()
        elif choice == "4":
            search_logs()
        elif choice == "5":
            show_summary()
        elif choice == "6":
            export_logs()
        elif choice == "7":
            break
        else:
            print("❌ Invalid choice")


if __name__ == "__main__":
    menu()