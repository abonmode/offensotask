#Job Application Screening
# Candidate Screening System

# Get candidate details
experience = int(input("Enter your experience in years: "))

technical_score = int(input("Enter your technical score: "))

# Display candidate details
print("\n----- Candidate Details -----")
print(f"Experience: {experience} years")
print(f"Technical Score: {technical_score}")

# Check eligibility
shortlisted = (experience >= 2 and technical_score >= 70) or (experience >= 1 and technical_score >= 90)

# Display candidate status
print("\n----- Candidate Status -----")

if shortlisted:
    print("Candidate Status: Shortlisted")
else:
    print("Candidate Status: Not Shortlisted")
