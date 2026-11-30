# Task Automation: Extract all email addresses from a .txt file
# and save them to another file - CodeAlpha Python Task 3

import os
import re

input_file = "input.txt"
output_file = "emails_found.txt"

# Create a sample input file if it doesn't exist
if not os.path.exists(input_file):
    sample = """Contact us at support@example.com or sales@example.org.
John's email is john.doe@gmail.com and Mary's is mary_k@yahoo.in.
Invalid ones like abc@ or @test.com should be ignored.
Repeated: support@example.com
"""
    with open(input_file, "w") as f:
        f.write(sample)
    print(f"Created sample {input_file}. You can replace it with your own text.\n")

# Read the file
with open(input_file, "r") as f:
    text = f.read()

# Regex pattern for email addresses
pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
emails = re.findall(pattern, text)

# Remove duplicates, keep order
unique_emails = list(dict.fromkeys(emails))

# Save to output file
with open(output_file, "w") as f:
    for email in unique_emails:
        f.write(email + "\n")

print(f"Found {len(emails)} email(s), {len(unique_emails)} unique.")
for email in unique_emails:
    print(" -", email)
print(f"\nSaved to {output_file}")