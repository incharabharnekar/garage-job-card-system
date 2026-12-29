# Garage Job Card System
cards = []

while True:
    print("\n1. Add  2. View  3. Update Status  4. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        reg = input("Reg No: ")
        owner = input("Owner: ")
        complaint = input("Complaint: ")
        cards.append([reg, owner, complaint, "Pending"])
        print("Job card added")

    elif choice == "2":
        if len(cards) == 0:
            print("No job cards yet. Add one first.")
        for card in cards:
            print("Reg No:", card[0], "| Owner:", card[1],
                  "| Complaint:", card[2], "| Status:", card[3])

    elif choice == "3":
        reg = input("Reg No: ")
        for card in cards:
            if card[0] == reg:
                card[3] = input("New status: ")
                print("Status updated")

    elif choice == "4":
        print("Thank You")
        break

    else:
        print("Wrong choice")