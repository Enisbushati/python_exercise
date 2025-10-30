list_1 = ["eno@gmail.com", "beko@gmail.com", "mek@gmail.com"]
list_2 = ["leko@icloud.com", "juri@outlook.com", "beko@gmail.com"]

merged_list = list_1 + list_2

unique_emails = []
for emails in merged_list:
    if emails not in unique_emails:
        unique_emails.append(emails)
domain_count = {}
for email in unique_emails:
    domain = email.split("@")[1]
    if domain in domain_count:
        domain_count[domain] += 1
    else:
        domain_count[domain] = 1
print("Unique email addresses:")
for email in unique_emails:
    print(email)
print("\nEmail domain counts:")
for domain, count in domain_count.items():
    print(f"{domain}: {count}")
