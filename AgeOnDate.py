from datetime import datetime
from dateutil.relativedelta import relativedelta

Birthday = input(f"Enter Your Birth Date (dd/mm/yyyy): ")
Birthday = datetime.strptime(Birthday, "%d/%m/%Y")
Date = input(f"Enter Date you would like to know age (dd/mm/yyyy): ")
Date = datetime.strptime(Date, "%d/%m/%Y")
Age = relativedelta(Date, Birthday)

print (f"You were born: {Birthday.strftime('%d/%m/%Y')}")
print (f"You choose the date {Date.strftime('%d/%m/%Y')}")
print (f"On that date you were {Age.years} Years, {Age.months} Months, and {Age.days} Days old")