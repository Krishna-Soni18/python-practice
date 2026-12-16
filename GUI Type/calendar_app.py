from tkinter import *
from tkinter import messagebox
import calendar


def show_calendar():
    try:
        year = int(year_field.get())
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid year, e.g. 2026")
        return

    if not 1 <= year <= 9999:
        messagebox.showerror("Error", "Year must be between 1 and 9999")
        return

    gui = Toplevel(root)
    gui.config(background="grey")
    gui.title(f"Calendar {year}")
    gui.geometry("650x750")

    Label(
        gui,
        text=calendar.calendar(year),
        font="Consolas 10 bold",
        justify=LEFT,
        bg="grey",
        fg="black",
    ).pack(padx=20, pady=20)


root = Tk()
root.title("Calendar")
root.geometry("300x150")

Label(root, text="Enter Year:").pack(pady=5)
year_field = Entry(root)
year_field.pack(pady=5)
Button(root, text="Show Calendar", command=show_calendar).pack(pady=10)

root.mainloop()
