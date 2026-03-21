import datetime

birth_year = int(input("Enter your birth year: "))
current_year = datetime.date.today().year

age = current_year - birth_year
print(f"You are approximately {age} years old.")
