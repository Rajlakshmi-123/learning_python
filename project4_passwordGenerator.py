import random
import string


def generate_password(length):
    """
    This function creates a random password.
    length = how long the password should be
    """

    # All the characters we can use
    letters = string.ascii_letters  # abcdefg...XYZ
    digits = string.digits  # 0123456789
    symbols = "!@#$%^&*"

    # Combine everything into one big pool
    all_characters = letters + digits + symbols

    # Start with an empty password
    password = ""

    # Add random characters one by one
    for i in range(length):
        random_char = random.choice(all_characters)
        password = password + random_char

    return password


# Main program starts here
print("🔐 Password Generator 🔐")
print("=" * 30)

# Ask user how long they want the password
length = int(input("How long should your password be? (8-20): "))

# Make sure it's a good length
if length < 8:
    print("Too short! Making it 8 characters.")
    length = 8
elif length > 20:
    print("Too long! Making it 20 characters.")
    length = 20

# Generate the password
password = generate_password(length)

# Show it to the user
print(f"\n✨ Your new password is: {password}")
print(f"Length: {len(password)} characters")
print("\n💡 Tip: Save this password somewhere safe!")