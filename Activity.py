print("DAILY ACTIVITY PLANNER")
homework =  int (input("Homework time in minutes:"))
free_time = input("Is there free time after homework? (yes / no):").strip().lower()
if homework > 30:
    print("That is A LOT of homework")
else: 
     print("Managable homework")

if free_time=="yes":
     print("Reminder:", "Pick a hobby for your free time")

if homework > 120:
     print("Plan:", "Start homework immediately")   
if homework < 30:
     print("Plan:","Finish homework")     