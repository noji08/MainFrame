import streamlit as st
import string
import random

def validate_password(password):
    errors = []
    if len(password) <= 8:
        errors.append("Password must be longer than 8 characters.")
    if not any(char in string.punctuation for char in password):
        errors.append("Password must contain at least one special character.")
    if not any(char.isdigit() for char in password):
        errors.append("Password must contain at least one number.")

    if errors == []:
        return "Password Accepted"
    else:
        return errors

def generate_strong_password(length=12):
    """Generate a random password that meets all requirements"""
    # Ensure password contains at least one of each required type
    password_chars = [
        random.choice(string.digits),  # At least one number
        random.choice(string.punctuation),  # At least one special character
    ]

    # Fill the rest with random characters from all categories
    all_chars = string.ascii_letters + string.digits + string.punctuation
    password_chars += [random.choice(all_chars) for _ in range(length - 2)]

    # Shuffle to avoid predictable patterns
    random.shuffle(password_chars)

    return ''.join(password_chars)

# Sidebar
with st.sidebar:
    st.header("Password Generator")

    if st.button("Generate Strong Password"):
        generated_password = generate_strong_password()
        st.code(generated_password, language=None)
        st.caption("Copy this password to use it")

# This is the "Frontend" part
st.title("Secure Password Validator - poop")

# Create a text box
user_password = st.text_input("Enter your password:", type="password")

# Create a button
if st.button("Check Strength"):
    result = validate_password(user_password)

    if result == "Password Accepted":
        st.success(result)
    else:
        for error in result:
            st.error(error)