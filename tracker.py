#task1
#NAME:Riyanshi Pahuja
#DATE:21/09/25
#PROJECT TITLE: Daily calorie tracker
print("Welcome to the Daily Calorie Tracker")
print("this tool will help you to track the amount of calories you consure throughout the day")


#task2
meal_name=[]
calorie_amount=[]
num_meal=int(input("enter number of meal for today"))

for i in range(num_meal):
    meal_name_v=input("enter the name of the meal")
    calorie_amount_v=int(input("enter the calorie amount"))
    meal_name.append(meal_name_v)
    calorie_amount.append(calorie_amount_v)
    

print("All meal")
print(meal_name)
print(calorie_amount)


#task3
total_calories=sum(calorie_amount)
print(total_calories)
average_calories=total_calories/num_meal
print(average_calories)


#task4
daily_limit=int(input("enter your daily limit"))
if total_calories > daily_limit:
    print("you exceeded your daily calorie limit")
elif total_calories < daily_limit:
    print("you are under your daily limit")
else:
    print("you met your daily limit")
    

#task5
breakfast = 350
lunch = 600
snack = 150
total = breakfast + lunch + snack
average = total / 3

# Print summary table using f-strings
print(f"Meal Name\tCalories")
print(f"--------------------------------")
print(f"Breakfast\t{breakfast}")
print(f"Lunch\t\t{lunch}")
print(f"Snack\t\t{snack}\n")
print(f"Total:\t\t{total}")
print(f"Average:\t{average:.2f}")

#task6


save = input("Would you like to save this report? (yes/no): ").strip().lower()

if save in ["yes", "y"]:
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = f"meal_report_{timestamp}.txt"

    with open(filename, "w") as file:
        file.write("=== Meal Summary Report ===\n")
        file.write(f"Timestamp: {datetime.now()}\n\n")
        file.write(report)

    print(f"\nReport saved successfully as '{filename}'.")
else:
    print("\nReport not saved.")


