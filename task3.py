import re

with open("emails.txt", "r") as file:
    text = file.read()

emails = re.findall(
    r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}', text
)

with open("output.txt", "w") as file:
    for email in emails:
        file.write(email + "\n")

print("Email addresses extracted successfully!")

print("Found Emails:")
for email in emails:
    print(email)