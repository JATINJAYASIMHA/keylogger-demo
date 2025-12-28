def main():
    print("=== Task 2: Keylogger Demo (Educational Purpose Only) ===")
    print("DISCLAIMER:")
    print("This program logs keystrokes ONLY inside this application.")
    print("No system-wide or background keylogging is performed.")
    print()

    consent = input("Do you consent to enable key logging? (yes/no): ").lower()

    if consent != "yes":
        print("Key logging not enabled. Exiting program.")
        return

    print("\nKey logging ENABLED.")
    print("Type your text below. Type 'EXIT' to stop logging.\n")

    with open("keystrokes.log", "w") as log_file:
        while True:
            user_input = input("> ")

            if user_input.upper() == "EXIT":
                print("\nKey logging stopped.")
                break

            log_file.write(user_input + "\n")

    print("Keystrokes saved to keystrokes.log")


if __name__ == "__main__":
    main()
