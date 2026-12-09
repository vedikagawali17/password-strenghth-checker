password=input("Enetr a test password:")
has_upper =any(c.isupper()for c in password)
has_lower=any(c.islower() for c in password)
has_digit=any(c.isdigit() for c in password)
has_special=any(not c.isalnum() for c in password)
score=sum([has_upper,has_lower,has_digit,has_special])
if len(password)<8:
    print("WEAK PASSWORD")
elif score == 4:
    print("Good variety of characters")
elif score >=2:
    print("Medium variety of characters")
else:
    print("Weak: Add more varieties of characters")