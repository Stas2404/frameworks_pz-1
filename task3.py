from datetime import date

user_year = int(input("Enter your year of birth: "))
current_year = date.today().year

age = current_year - user_year
print(f"Currently you should be {age} years old")