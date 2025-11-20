import store as s
def register():
    first_name=input("Enter your first name:")
    last_name=input("Enter your last name:")
    dob=input("Enter your date of birth(in DD/MM/YYYY format):")
    enrollment_no= input("Enter your enrollment number:")
    scholar_no=input("Enter scholar number with '-'(hyphens):")
    course=input("Enter your course:")
    branch=input("Enter your branch:")
    address=input("Enter your address:")
    email=input("Enter your email address:")
    contact=input("Enter your contact number:")
    username=input("Enter a username which you will use for login:")
    password=input("Enter password which you want to set for this account:")

    if username in s.user_pass.keys():
        print("Username already exists")
        return
    
    s.user_pass[username]=password
    s.details[username]={"first_name": first_name,"last_name": last_name,"dob": dob,
        "enrollment_no": enrollment_no, "scholar_no": scholar_no,"course": course,
        "branch": branch,"address": address,"email": email,"contact": contact }
    print("Registered successfully")
    