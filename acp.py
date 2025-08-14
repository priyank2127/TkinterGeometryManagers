import tkinter as tk
from datetime import date

def calculate_age():
    try:
        day = int(entry_day.get())
        month = int(entry_month.get())
        year = int(entry_year.get())

        dob = date(year, month, day)
        today = date.today()

        years = today.year - dob.year
        months = today.month - dob.month
        days = today.day - dob.day

        if days < 0:
            months -= 1
            if today.month == 1: 
                days += (date(today.year - 1, 12, 31) - date(today.year - 1, 12, 1)).days + 1
            else:
                days += (date(today.year, today.month, 1) - date(today.year, today.month - 1, 1)).days

        if months < 0:
            years -= 1
            months += 12

        result_label.config(text=f"You are {years} years, {months} months, and {days} days old.")

    except ValueError:
        result_label.config(text="Invalid input. Please enter valid numbers for date, month, and year.")
    except Exception as e:
        result_label.config(text=f"An error occurred: {e}")

app = tk.Tk()
app.title("Age Calculator")
tk.Label(app, text="Enter your Date of Birth:").pack(pady=10)
frame_dob = tk.Frame(app)
frame_dob.pack()
tk.Label(frame_dob, text="Day:").pack(side=tk.LEFT)
entry_day = tk.Entry(frame_dob, width=5)
entry_day.pack(side=tk.LEFT, padx=5)
tk.Label(frame_dob, text="Month:").pack(side=tk.LEFT)
entry_month = tk.Entry(frame_dob, width=5)
entry_month.pack(side=tk.LEFT, padx=5)
tk.Label(frame_dob, text="Year:").pack(side=tk.LEFT)
entry_year = tk.Entry(frame_dob, width=7)
entry_year.pack(side=tk.LEFT, padx=5)
calculate_button = tk.Button(app, text="Calculate Age", command=calculate_age)
calculate_button.pack(pady=10)
result_label = tk.Label(app, text="", font=("Arial", 12))
result_label.pack(pady=10)
app.mainloop()