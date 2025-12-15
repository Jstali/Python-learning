from datetime import datetime


def find_zodiac_sign(day, month):
    """Return the zodiac sign for given day and month."""
    if (month == 3 and day >= 21) or (month == 4 and day <= 19):
        return "Aries ♈"
    elif (month == 4 and day >= 20) or (month == 5 and day <= 20):
        return "Taurus ♉"
    elif (month == 5 and day >= 21) or (month == 6 and day <= 20):
        return "Gemini ♊"
    elif (month == 6 and day >= 21) or (month == 7 and day <= 22):
        return "Cancer ♋"
    elif (month == 7 and day >= 23) or (month == 8 and day <= 22):
        return "Leo ♌"
    elif (month == 8 and day >= 23) or (month == 9 and day <= 22):
        return "Virgo ♍"
    elif (month == 9 and day >= 23) or (month == 10 and day <= 22):
        return "Libra ♎"
    elif (month == 10 and day >= 23) or (month == 11 and day <= 21):
        return "Scorpio ♏"
    elif (month == 11 and day >= 22) or (month == 12 and day <= 21):
        return "Sagittarius ♐"
    elif (month == 12 and day >= 22) or (month == 1 and day <= 19):
        return "Capricorn ♑"
    elif (month == 1 and day >= 20) or (month == 2 and day <= 18):
        return "Aquarius ♒"
    else:
        return "Pisces ♓"


def find_age(birth_date):
    """Calculate age from birth date."""
    today = datetime.today()
    age = today.year - birth_date.year
    # Adjust if birthday hasn’t happened yet this year
    if (today.month, today.day) < (birth_date.month, birth_date.day):
        age -= 1
    return age


def astrology_message(sign):
    """Simple messages for each zodiac sign."""
    messages = {
        "Aries ♈": "You are bold and full of energy. Great things await you!",
        "Taurus ♉": "Your patience and determination make you unstoppable.",
        "Gemini ♊": "Your curiosity and communication skills shine today!",
        "Cancer ♋": "Your caring heart makes people feel at home.",
        "Leo ♌": "You’re a born leader — your confidence inspires others.",
        "Virgo ♍": "Your attention to detail and kindness bring harmony.",
        "Libra ♎": "Balance is your superpower. Peace follows you.",
        "Scorpio ♏": "You’re intense and passionate — nothing stops you!",
        "Sagittarius ♐": "Adventure and optimism are your best traits.",
        "Capricorn ♑": "Hard work and wisdom make your dreams real.",
        "Aquarius ♒": "You think differently — and that’s your magic.",
        "Pisces ♓": "Your creativity and empathy make the world softer."
    }
    return messages.get(sign, "The stars are still deciding your fate!")


def main():
    print("🌟 Welcome to the Age & Astrology Finder 🌟")
    name = input("Enter your full name: ")

    dob_input = input("Enter your date of birth (DD-MM-YYYY): ")
    birth_date = datetime.strptime(dob_input, "%d-%m-%Y")

    age = find_age(birth_date)
    zodiac = find_zodiac_sign(birth_date.day, birth_date.month)
    message = astrology_message(zodiac)

    print("\n-------------------------------------------")
    print(f"Hello, {name}! ✨")
    print(f"Your Age: {age} years old")
    print(f"Your Zodiac Sign: {zodiac}")
    print(f"Astrology Message: {message}")
    print("-------------------------------------------")


# Run the program
main()
