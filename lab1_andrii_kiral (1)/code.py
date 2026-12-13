from datetime import datetime

student_name = "Andrii Kiral"
city = "Lviv"
current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

print(f"Student {student_name} started coding on {current_time} in {city}!")
