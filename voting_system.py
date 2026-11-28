print("Welcome to Voting System!")

age = int(input("Enter your age: "))

if age >= 18:
    print("\nYou are eligible to vote.")

    print("\nCandidates:")
    print("1. Candidate A")
    print("2. Candidate B")
    print("3. Candidate C")

    choice = input("Enter your vote (1/2/3): ")

    if choice == "1":
        print("You voted for Candidate A.")

    elif choice == "2":
        print("You voted for Candidate B.")

    elif choice == "3":
        print("You voted for Candidate C.")

    else:
        print("Invalid voting choice!")

else:
    print("Sorry! You are not eligible to vote.")

print("\nThank you for using the voting system!")
