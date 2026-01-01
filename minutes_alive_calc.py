 

def calculate_minutes(age_year):
    Days_in_year = 365.25
    Hours_in_day = 24
    Minutes_in_hour = 60
    
    total_days = age_year*Days_in_year
    total_hours = total_days * Hours_in_day
    total_minutes = total_hours * Minutes_in_hour


    return round(total_days) , round(total_hours),round(total_minutes)


while True:
    try:
        age = float(input("Enter your in years: "))
        days , hours, minutes = calculate_minutes(age)

        print("\n You are approx: ")
        print(f" - {days} days old")
        print(f" - {hours} hours old")
        print(f" - {minutes} minutes old")

        again = input("Would you like to try again ? (y/n)").strip().lower()

        if again != 'y':
            print("Good bye")
            break
    except:
        print("Please enter valid number for age.")    