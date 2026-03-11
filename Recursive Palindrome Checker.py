def palindrome(s):
    if len(s) <= 1:
        return True
    if s[0] == s[-1]:
        return palindrome(s[1:-1])
    else:
        return False


while True:
    print("\nPalindrome Checker")
    print("1. Check Palindrome")
    print("2. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        text = input("Enter a word or number: ")
        text = text.lower()

        if palindrome(text):
            print("It is a Palindrome")
        else:
            print("It is not a Palindrome")

    elif choice == 2:
        print("Program Ended")
        break

    else:
        print("Invalid choice")