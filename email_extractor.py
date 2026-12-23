
import re
text = """
Contact us at support@gmail.com
For queries: student123@yahoo.com
Office email: info@company.in
"""
emails = re.findall(
    r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}',
    text
)
print("===== EMAIL EXTRACTOR =====")
print("\nExtracted Email Addresses:")
for email in emails:
    print(email)
print("\nTotal Emails Found:", len(emails))
