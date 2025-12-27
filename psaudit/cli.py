from psaudit.audit import analyze_sample_passwords
def run():
    print("Password Security Audit Tool")
    print("============================")
    print("1 - Analyze sample passwords")
    print("2 - Exit")

    choice = input("Select an option: ")

    if choice == "1":
        analyze_sample_passwords()
    elif choice == "2":
        print("Exiting...")
    else:
        print("Invalid option")