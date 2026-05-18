from tkinter import *
import calendar
from tkinter.font import BOLD


def Calendar_see():
    calendar1 =Tk()
    calendar1.config(background="white")
    calendar1.title("Calendar")
    calendar1.geometry("280x170")
    get_year = int(year_entry.get())
    calendar_content = calendar.calendar(get_year)
    year_calendar = Label(calendar1, text=calendar_content,bg="White",font=("Arial",11,))
    year_calendar.grid(row=5, column=1)
    calendar1.mainloop()

if __name__ == '__main__':
    root = Tk()
    root.config(background="White")
    root.title("Calendar by Leo")
    root.geometry("280x170")

    name = Label(root, text="Calendar by Leo", bg="White",font=("Arial",12,))
    name.grid(row=1, column=1)
    year =Label(root, text="Year",bg="White",font=("Arial",11))
    year.grid(row=2, column=1)
    year_entry = Entry(root,bg="White",font=("Arial",11))
    year_entry.grid(row=3, column=1)
    show_button = Button(root, text="Show Calendar",fg="black",bg="White",
                     font=("Arial",15,"bold"),command=Calendar_see)
    show_button.grid(row=4, column=1)

    root.mainloop()

