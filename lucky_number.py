def lucky_number_finder():
    print("Welcome to the Lucky Number Finder")
    name = input("enter your full name : ")
    date_birth = input("enter the DOB (MM-DD-YYYY): ")
    digits = [int(ch) for ch in date_birth if ch.isdigit()]
    total = sum(digits)
    while total > 10:
        total = sum(int(d) for d in str(total))

    print("hello", name)
    print("This is your Lucky Number :", total)


lucky_number_finder()
