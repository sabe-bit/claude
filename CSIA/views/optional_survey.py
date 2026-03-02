from tkinter import *
from tkinter import messagebox
import csv
from config import data_path


def open_survey():
    def submit_survey():
        with open(data_path("survey_responses.csv"), "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                age_var.get(),
                gender_var.get(),
                recommend_var.get(),
                experience_var.get()
            ])
        messagebox.showinfo("Thank you", "Thank you for your feedback!")
        survey.destroy()

    survey = Toplevel()
    survey.title("Help Us Improve")
    survey.geometry("400x500")
    survey.configure(bg="white")

    Label(survey, text="@cookie.inc", font=("Arial", 10), bg="white", fg="gray").pack(pady=(10, 5))
    Label(survey, text="HELP US IMPROVE", font=("Arial", 18, "bold"), bg="white", fg="#333").pack(pady=5)
    Label(survey, text="Thank you for your feedback", font=("Arial", 10), bg="white", fg="gray").pack(pady=(0, 10))

    # Age
    Label(survey, text="How old are you?", font=("Arial", 12), bg="white").pack()
    age_var = StringVar()
    for age in [">20", "20-30", "30-40", "40-50", "50-60", "<60"]:
        Radiobutton(survey, text=age, variable=age_var, value=age, bg="white").pack(anchor="w", padx=100)

    # Gender
    Label(survey, text="What is your gender?", font=("Arial", 12), bg="white", pady=5).pack()
    gender_var = StringVar()
    for gender in ["male", "female", "other"]:
        Radiobutton(survey, text=gender, variable=gender_var, value=gender, bg="white").pack(anchor="w", padx=100)

    # Recommend
    Label(survey, text="How likely are you to recommend our cookies and services to others?", font=("Arial", 12), bg="white", pady=5, wraplength=380, justify="center").pack()
    recommend_var = StringVar()
    for i in ["Never", "Rarely", "Sometimes", "Often", "Definitely"]:
        Radiobutton(survey, text=i, variable=recommend_var, value=i, bg="white").pack(anchor="w", padx=100)

    # Experience
    Label(survey, text="How would you rate your overall experience with our cookie?", font=("Arial", 12), bg="white", pady=5, wraplength=380, justify="center").pack()
    experience_var = StringVar()
    for i in ["Terrible", "Bad", "Okay", "Good", "Amazing"]:
        Radiobutton(survey, text=i, variable=experience_var, value=i, bg="white").pack(anchor="w", padx=100)

    Button(survey, text="Submit", command=submit_survey, bg="#F4C7C3", font=("Arial", 12, "bold"), width=15).pack(pady=20)
