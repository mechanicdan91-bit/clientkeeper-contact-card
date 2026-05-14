
first_name = input("Enter client's first name: ")
last_name = input("Enter client's last name: ")
email = input("Enter client's email address: ")
company = input("Enter client's company: ")
status = input("Enter client's status (e.g., Lead, Prospect, Customer): ")
note = input("Enter any notes about the client: ")
next_action = input("Enter the next action to take with the client: ")

clean_first_name = first_name.strip().title()
clean_last_name = last_name.strip().title()
clean_email = email.strip().lower()
clean_company = company.strip().title()
clean_status = status.strip().title()
clean_note = note.strip().capitalize()
clean_next_action = next_action.strip().title()

full_name = clean_first_name + " " + clean_last_name

print("ClientKeeper")
print("=" * 20)
print("Client Card")
print("-" * 20)
print("Name: " + full_name)
print("Email: " + clean_email)
print("Company: " + clean_company)
print("Status: " + clean_status)
print("Note: " + clean_note)
print("Next Action: " + clean_next_action)