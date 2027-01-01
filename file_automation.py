
import re

print("====================================")
print("       EMAIL EXTRACTOR PROJECT")
print("====================================")

# Sample text
text = """
Contact: support@gmail.com
Student: student123@gmail.com
Company: codealpha@gmail.com
Help: help@yahoo.com
Manager: manager123@outlook.com
"""

# Extract email addresses
emails = re.findall(
    r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}',
    text
)

# Display extracted emails
print("\nExtracted Email Addresses:")
print("------------------------------------")

for number, email in enumerate(emails, start=1):
    print(number, ".", email)

print("------------------------------------")
print("Total Emails Found:", len(emails))

print("\nEmail Extraction Completed Successfully!")
print("====================================")
