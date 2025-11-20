# STUDENT REGISTRATION SYSTEM
# Developed by: Krishnakant Patel
# Enrollment No: 0157AL231114
# Batch: 5 (MTF) - 2027
# Batch Time: 10:30 AM

students = {}
logged_user = ''
logged = False


# ----------------------- REGISTRATION FUNCTION -----------------------
def register():
    global students
    print("\n--- Student Registration ---")
    username = input("Enter Username: ").strip()

    if username in students:
        print("❌ Username already exists. Try another one.")
        return

    password = input("Enter Password: ").strip()
    name = input("Enter Full Name: ").strip()
    age = input("Enter Age: ").strip()
    gender = input("Enter Gender: ").strip()
    email = input("Enter Email: ").strip()
    phone = input("Enter Phone Number: ").strip()
    address = input("Enter Address: ").strip()
    dob = input("Enter Date of Birth (DD/MM/YYYY): ").strip()
    branch = input("Enter Branch: ").strip()
    roll = input("Enter Roll Number: ").strip()

    students[username] = {
        "password": password,
        "name": name,
        "age": age,
        "gender": gender,
        "email": email,
        "phone": phone,
        "address": address,
        "dob": dob,
        "branch": branch,
        "roll": roll
    }

    print("✅ Registration Successful!\n")


# ----------------------- LOGIN FUNCTION -----------------------
def login():
    global logged_user, logged
    print("\n--- Student Login ---")
    username = input("Enter Username: ").strip()
    password = input("Enter Password: ").strip()

    if username in students and students[username]["password"] == password:
        logged_user = username
        logged = True
        print(f"✅ Login Successful! Welcome, {students[username]['name']}.\n")
    else:
        print("❌ Invalid Username or Password.\n")


# ----------------------- SHOW PROFILE FUNCTION -----------------------
def show_profile():
    global logged_user, logged
    if not logged:
        print("⚠️ You need to login first.\n")
        return

    print("\n--- Student Profile ---")
    user = students[logged_user]
    for key, value in user.items():
        if key != "password":
            print(f"{key.capitalize()}: {value}")
    print("-----------------------------\n")


# ----------------------- UPDATE PROFILE FUNCTION -----------------------
def update_profile():
    global logged_user, logged
    if not logged:
        print("⚠️ You need to login first.\n")
        return

    user = students[logged_user]
    print("\n--- Update Profile ---")
    print("Available fields to update:")
    for key in user.keys():
        if key != "password":
            print(f"- {key}")

    field = input("Enter field name to update: ").lower().strip()

    if field in user and field != "password":
        new_value = input(f"Enter new value for {field}: ").strip()
        user[field] = new_value
        print(f"✅ {field.capitalize()} updated successfully!\n")
    else:
        print("❌ Invalid field name.\n")


# ----------------------- LOGOUT FUNCTION -----------------------
def logout():
    global logged_user, logged
    if logged:
        print(f"👋 {students[logged_user]['name']}, you have been logged out.\n")
        logged = False
        logged_user = ''
    else:
        print("⚠️ You are not logged in.\n")


# ----------------------- TERMINATE FUNCTION -----------------------
def terminate():
    print("🔚 Exiting Student Registration System...")
    exit()


# ----------------------- MAIN FUNCTION -----------------------
def main():
    print("==========================================")
    print("   WELCOME TO LNCT STUDENT PORTAL   ")
    print("==========================================")

    while True:
        try:
            response = input('''
Choose option:
1. Register Student
2. Login
3. Show Profile
4. Update Profile
5. Logout
6. Main Menu
7. Exit
Select option (1-7): ''').strip()

            if response == '1':
                register()
            elif response == '2':
                login()
            elif response == '3':
                show_profile()
            elif response == '4':
                update_profile()
            elif response == '5':
                logout()
            elif response == '6':
                continue
            elif response == '7':
                terminate()
            else:
                print("❌ Invalid Choice! Please select a valid option (1-7).\n")
        except Exception as e:
            print(f"⚠️ Error: {e}. Please try again.\n")


# Run program
if __name__ == "__main__":
    main()
