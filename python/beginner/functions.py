def greet(name, greeting="Hello"):
    print(f"{greeting}, {name}!")

greet("Alice", "Hi")  # Output: Hi, Alice!
greet("Bob")  # Output: Hello, Bob!

def student_info(*args, **kwargs):
    print("Positional arguments:", args)
    print("Keyword arguments:", kwargs) 
student_info("Alice", "Bob", age=20, grade="A") #Output:
# Positional arguments: ('Alice', 'Bob')    
# Keyword arguments: {'age': 20, 'grade': 'A'}


#No of days per month
month_days = [0,31,28,31,30,31,30,31,31,30,31,30,31]
def is_leap(year):
    """Return True for leap years, False for non-leap years."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

def days_in_month(year, month):
    """Return number of days in that month in that year."""
    if not 1 <= month <= 12:
        return "Invalid Month"
    if month == 2 and is_leap(year):
        return 29
    return month_days[month]
print(days_in_month(2020, 2))  # Output: 29