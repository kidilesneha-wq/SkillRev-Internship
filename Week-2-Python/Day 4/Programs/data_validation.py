# Email and Mobile Number Validation using Regex

import re

email_pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
mobile_pattern = r"[6-9]\d{9}"

email = input("Enter your email address: ")
mobile = input("Enter your 10-digit mobile number: ")

if re.fullmatch(email_pattern, email):
    print("Valid email address.")
else:
    print("Invalid email address.")

if re.fullmatch(mobile_pattern, mobile):
    print("Valid mobile number.")
else:
    print("Invalid mobile number.")
    