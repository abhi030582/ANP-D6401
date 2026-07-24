# List to store chat messages
chat_history = []

while True:
    print("\n====== Chat Application ======")
    print("1. Send Message")
    print("2. View Chat History")
    print("3. Delete Last Message")
    print("4. Exit")

    choice = input("Enter your choice: ")

    # Send Message
    if choice == "1":
        message = input("Enter your message: ").strip()

        # Validation 1: Empty message
        if message == "":
            print("❌ Message cannot be empty.")

        # Validation 2: Maximum length
        elif len(message) > 100:
            print("❌ Message should not exceed 100 characters.")

        else:
            chat_history.append(message)
            print("✅ Message sent successfully.")

    # View Chat History
    elif choice == "2":

        if len(chat_history) == 0:
            print("📭 No messages available.")

        else:
            print("\n------ Chat History ------")
            for index, msg in enumerate(chat_history, start=1):
                print(f"{index}. {msg}")

    # Delete Last Message
    elif choice == "3":

        if len(chat_history) == 0:
            print("❌ No messages to delete.")

        else:
            removed = chat_history.pop()
            print(f"🗑 Deleted: {removed}")

    # Exit
    elif choice == "4":
        print("Thank you for using the Chat Application!")
        break

    else:
        print("❌ Invalid choice. Please select 1-4.")
