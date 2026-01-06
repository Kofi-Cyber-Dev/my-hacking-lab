import random
import string

# This function creates a password
def generate_password(length=12):
    characters = string.ascii_letters + string.digits + "!@#$%^&*"
    return ''.join(random.choice(characters) for i in range(length))

print("--- Client Project Password Generator ---")
print("New Secure Password: " + generate_password())

