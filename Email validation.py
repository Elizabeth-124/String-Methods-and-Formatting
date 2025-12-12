name=input("Enter your full name").title()
email=input("Enter your email address").lower().strip()
valid=True
if ("@") not in email:
    valid=False
if email[-4:] !=".com" and email[-4:] != ".edu":  
    valid=False
if valid:
    print (f"User {name}registered with {email}")  
else:
    print(f"Error {email} is not a valid address") 

