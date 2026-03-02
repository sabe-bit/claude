from tkinter import *
from tkinter import messagebox
import csv, smtplib
from email.message import EmailMessage
from services.approve_server import ApproveServer
from views.manager_screen import manager_initial

def login_register():

    # ─── Flask server (unchanged) ────────────────────────────
    server = ApproveServer()
    server.run()

    admin = "co.sabe2310@gmail.com"

    def csv_array():
        arr_csv = []

        with open('users.csv', newline='') as csvfile:
            reader = csv.reader(csvfile)
            for row in reader:
                arr_csv.append(row)
        return arr_csv
    # ─── simple User class (unchanged) ──────────────────────
    class User:
        def __init__(self, username, password):
            self.username = username
            self.password = password

        def binary_search(self):
            arr_csv=csv_array()

            low = 0
            high = len(arr_csv) - 1  # because index start with 0

            while low <= high:
                mid = (low + high) // 2
                if arr_csv[mid][0] < self.username:
                    low = mid + 1
                else:
                    high = mid - 1

            return low # returns index
        def save_to_csv(self):  # save username on csv file in sorted state
            arr_csv=csv_array()
            index=self.binary_search()

            arr_csv.insert(index, [self.username, self.password])

            with open("users.csv", "w", newline='') as csvfile:
                writer = csv.writer(csvfile)
                writer.writerows(arr_csv)

        def find_csv(self): # find username
            arr_csv=csv_array()
            index=self.binary_search()
            return arr_csv[index] #return username and password


    # ─── SINGLE root window ─────────────────────────────────
    root = Tk()  # ← THE ONLY Tk() IN THE PROGRAM
    root.geometry("600x420")


    # ─── menu on root (replaces second Tk + mainloop) ───────
    def login_register_gui():
        root.title("Login or Register")
        Button(root, text="Login", font=('Arial', 20), command=login_gui).pack(pady=30)
        Button(root, text="Register", font=('Arial', 20), command=register_gui).pack(pady=30)


    # ─── login window (now Toplevel) ────────────────────────
    def login_gui():
        login_window = Toplevel(root)
        login_window.geometry("600x420")

        Label(login_window, text="Username", font=('Arial', 20)).pack(pady=5)
        username_entry = Entry(login_window)
        username_entry.pack(pady=5)

        Label(login_window, text="Password", font=('Arial', 20)).pack(pady=5)
        password_entry = Entry(login_window, show="*")
        password_entry.pack(pady=5)

        Button(
            login_window, text="Login", font=('Arial', 20),
            command=lambda: login_process()
        ).pack(pady=20)

        def login_process():
            username = username_entry.get()
            password = password_entry.get()
            uandp=User(username, password).find_csv()
            if uandp[0]==username and uandp[1]==password:
                Label(login_window, text="✅ login successful",
                      font=('Arial', 14)).pack(pady=10)
                manager_initial()
            else:
                Label(login_window, text="login failed",
                      font=('Arial', 14)).pack(pady=10)





    # ─── main app window (Toplevel) ─────────────────────────
    def create_main_window():
        win = Toplevel(root)  # was Tk()
        win.geometry("600x420")
        win.title("Main Window")
        Label(win, text="Welcome to the Main Window", font=('Arial', 20)).pack(pady=20)


    # ─── register window (Toplevel) ─────────────────────────
    def register_gui():
        register_window = Toplevel(root)  # was Tk()
        register_window.geometry("600x420")

        Label(register_window, text="Username", font=('Arial', 20)).pack(pady=5)
        username_entry = Entry(register_window);
        username_entry.pack(pady=5)

        Label(register_window, text="Password", font=('Arial', 20)).pack(pady=5)
        password_entry = Entry(register_window, show="*");
        password_entry.pack(pady=5)

        Label(register_window, text="Gmail address", font=('Arial', 20)).pack(pady=5)
        gmail_entry = Entry(register_window);
        gmail_entry.pack(pady=5)

        Label(register_window, text="Gmail password", font=('Arial', 20)).pack(pady=5)
        gmail_password = Entry(register_window, show="*");
        gmail_password.pack(pady=5)

        def register_process():
            username = username_entry.get()
            password = password_entry.get()
            sender = gmail_entry.get()
            sender_pw = gmail_password.get()

            approval_link = f"http://localhost:5000/approve?username={username}"

            msg = EmailMessage()
            msg['Subject'] = "New account request"
            msg['From'] = sender
            msg['To'] = admin
            msg.set_content(
                f"A new user has requested access:\n\n"
                f"Username: {username}\n\n"
                f"Approve here:\n{approval_link}"
            )

            with open("users.csv", mode="r", newline='') as file:
                reader = csv.reader(file)
                for row in reader:
                    if row[0] == username:
                        messagebox.showerror("Username Taken", "That username already exists.")
                        return  # Stop registration immediately

            try:
                with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
                    smtp.login(sender, sender_pw)
                    smtp.send_message(msg)
                messagebox.showinfo("Email Sent", "Verification email sent to admin.")
            except Exception as e:
                messagebox.showerror("Email Error", str(e))
                return

            server.flag, server.username = False, None
            wait_lbl = Label(register_window, text="Waiting for admin approval…", font=('Arial', 20))
            wait_lbl.pack(pady=10)

            def poll():
                if server.flag:
                    if server.username == username:
                        wait_lbl.config(text="✅ Account approved!")
                        User(username, password).save_to_csv()
                        Label(register_window, text="✅ Saved to users.csv",
                              font=('Arial', 14)).pack(pady=10)
                    else:
                        wait_lbl.config(text=" Approval mismatch.")
                    return
                register_window.after(1000, poll)

            poll()

        Button(register_window, text="Register", font=('Arial', 20),
               command=register_process).pack(pady=30)


    # ─── start GUI ──────────────────────────────────────────
    login_register_gui()
    root.mainloop()  # ONLY mainloop in the entire program
