print("=" * 50)
print("Welcome to the Python Resume Builder!")
print("=" * 50)

# Collect user information
name = input("\nEnter your full name: ")
email = input("Enter your email address: ")
phone = input("Enter your phone number: ")
address = input("Enter your address: ")
summary = input("Write a brief summary about yourself: ")
education = input("Enter your education: ")
experience = input("Enter your work experience: ")

skills_input = input("List your skills (comma separated): ")
skills_list = skills_input.split(",")

# Format skills
formatted_skills = ""
for skill in skills_list:
    formatted_skills += f"- {skill.strip()}\n"

# Create resume
resume = f"""
{'=' * 50}
{name.center(50)}
{'=' * 50}

CONTACT INFORMATION
{'-' * 50}
Email: {email}
Phone: {phone}
Address: {address}

PROFESSIONAL SUMMARY
{'-' * 50}
{summary}

EDUCATION
{'-' * 50}
{education}

WORK EXPERIENCE
{'-' * 50}
{experience}

SKILLS
{'-' * 50}
{formatted_skills}

{'=' * 50}
"""

# Display resume
print("\n" + resume)

# Save to file
filename = f"{name.replace(' ', '_')}_resume.txt"
with open(filename, "w") as file:
    file.write(resume)

print(f"✓ Resume saved as {filename}")