# RANDOM PASSWORD GENERATOR
# Generates only 8-character password

import random
import string

# Password length fixed to 8
length = 8

# Characters used in password
characters = string.ascii_letters + string.digits + string.punctuation

# Generate random password
password = ""
for i in range(length):
    password += random.choice(characters)

# Display password
print("Generated 8-Character Password:", password)