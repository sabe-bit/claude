from tkinter import *
from views.login_register import login_register
from views.customer_screen import purchase_screen

def main():
    def open_manager_login():
        login_register()

    def open_customer_screen():
        purchase_screen()

    root = Tk()
    root.title("Choose Mode")
    root.geometry("600x400")
    root.resizable(False, False)

    frame = Frame(root)
    frame.pack(expand=True, fill='both')

    manager_btn = Button(frame, text="Manager", font=("Arial", 24), bg="gold", fg="black",
                         command=open_manager_login)
    manager_btn.pack(side=LEFT, expand=True, fill='both')

    customer_btn = Button(frame, text="Customer", font=("Arial", 24), bg="lightgreen", fg="black",
                          command=open_customer_screen)
    customer_btn.pack(side=RIGHT, expand=True, fill='both')

    root.mainloop()