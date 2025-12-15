from datetime import datetime


def find_lucky_number(name, dob):
    """Generate a unique number (1-9) based on name and birth date."""
    # Convert letters in name to numbers (A=1, B=2, ..., Z=26)
    name_value = sum(ord(ch.lower()) - 96 for ch in name if ch.isalpha())

    # Extract digits from DOB (like 05-05-1999 → [0,5,0,5,1,9,9,9])
    digits = [int(ch) for ch in dob if ch.isdigit()]
    dob_value = sum(digits)

    # Combine both and reduce to a single digit
    total = name_value + dob_value
    while total > 9:
        total = sum(int(d) for d in str(total))

    return total


def get_bible_quote(number):
    """Return a Bible quote based on the lucky number."""
    quotes = {
        1: "Philippians 4:13 - 'I can do all things through Christ who strengthens me.'",
        2: "Psalm 23:1 - 'The Lord is my shepherd; I shall not want.'",
        3: "Jeremiah 29:11 - 'For I know the plans I have for you, declares the Lord.'",
        4: "Proverbs 3:5 - 'Trust in the Lord with all your heart.'",
        5: "Isaiah 40:31 - 'Those who hope in the Lord will renew their strength.'",
        6: "Matthew 5:9 - 'Blessed are the peacemakers, for they shall be called children of God.'",
        7: "Romans 8:28 - 'All things work together for good to those who love God.'",
        8: "Psalm 46:1 - 'God is our refuge and strength, an ever-present help in trouble.'",
        9: "John 3:16 - 'For God so loved the world that He gave His one and only Son.'"
    }
    return quotes.get(number, "God's grace is always with you.")


def main():
    print("🙏 Welcome to the Bible Quote Finder 🙏")

    # Input from user
    name = input("Enter your full name: ")
    dob = input("Enter your date of birth (DD-MM-YYYY): ")

    # Calculate number & verse
    lucky_number = find_lucky_number(name, dob)
    quote = get_bible_quote(lucky_number)

    # Display result
    print("\n-------------------------------------------")
    print(f"Hello, {name}! ✨")
    print(f"Your Lucky Number (from name & DOB): {lucky_number}")
    print(f"Bible Verse for You:\n{quote}")
    print("-------------------------------------------")


# Run the program
main()
