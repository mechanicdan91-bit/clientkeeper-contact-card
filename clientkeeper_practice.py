
first_name = "  alice  "
last_name = "  johnson  "
email = "  ALICE@EXAMPLE.COM  "
company = "  acme corp  "
status = "  lead  "
note = "  met at networking event. interested in a follow-up call.  "
next_action = "  send follow-up email  "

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
print("Contact Card")
print("-" * 20)
print("Name: " + full_name)
print("Email: " + clean_email)
print("Company: " + clean_company)
print("Status: " + clean_status)
print("Note: " + clean_note)
print("Next Action: " + clean_next_action)