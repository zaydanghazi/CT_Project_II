
import json
import secrets

# LOAD DATABASE

with open("database.json", "r") as file:
    fp_database = json.load(file)

with open("account.json", "r") as file:
    account = json.load(file)


# SAVE FINGERPRINT DATABASE

def save_fingerprints():
    with open("database.json", "w") as file:
        json.dump(fp_database, file, indent=4)


# REGISTER FINGERPRINT

def register_fingerprint(x):
    if x in fp_database:
        print("Fingerprint already registered!")
    else:
        fp_database.append(x)
        save_fingerprints()
        print("Fingerprint successfully registered!")


# DELETE FINGERPRINT

def delete_fingerprint(x):
    if x in fp_database:
        fp_database.remove(x)
        save_fingerprints()
        print("Fingerprint successfully deleted!")
    else:
        print("Fingerprint not found!")


# FINGERPRINT MATCHING

def fpm(x):
    if x in fp_database:
        print("Fingerprint matched!")
        return True
    else:
        print("Fingerprint doesn't match!")
        return False


# SEND SIMULATED OTP

def send_OTP(phone):
    otp = str(secrets.randbelow(900000) + 100000)

    print("\nOTP sent to", phone)
    print("SIMULATED SMS OTP:", otp)

    return otp


# VERIFY OTP

def verify_OTP(otp):
    for i in range(3):
        user_otp = input("Enter OTP: ")

        if user_otp == otp:
            print("OTP verified!")
            return True
        else:
            print("Incorrect OTP! Attempts remaining:", 2-i)

    print("OTP verification failed")
    return False


# UNLOCK SYSTEM

def unlock():

    fingerprint_verified = False

    for i in range(3):
        fingerprint = input(
            "Input fingerprint attempt " + str(i+1) + ": "
        )

        if fpm(fingerprint):
            fingerprint_verified = True
            break

    if fingerprint_verified:
        print("ACCESS GRANTED!")
        return

    print("\nAll fingerprint attempts failed.")
    print("Proceeding to OTP authentication.")

    otp = send_OTP(account["phone"])

    if verify_OTP(otp):
        print("ACCESS GRANTED THROUGH OTP")
    else:
        print("ACCESS DENIED")


# MAIN MENU

while True:

    print("\nFINGERPRINT AUTHENTICATION SYSTEM")
    print("a. Unlock")
    print("b. Register new fingerprint")
    print("c. Delete existing fingerprint")
    print("d. Exit")

    action = input("Choose action: ").lower()

    if action == "a":
        unlock()

    elif action == "b":
        register_fp = input("Register your fingerprint: ")
        register_fingerprint(register_fp)

    elif action == "c":
        delete_fp = input("Which fingerprint do you want to delete?: ")
        delete_fingerprint(delete_fp)

    elif action == "d":
        print("System shutting down...")
        break

    else:
        print("Invalid action!")
