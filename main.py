
from datetime import datetime

from tkinter import *
from tkinter import ttk
import tkinter as tk

def safe_int_conversion(s):
    try:
        integer_value = int(s)
        return integer_value
    except ValueError:
        print(f"Error '{s}' cannot be converted to an integer.")
        return None
    except TypeError:
        print(f"Error: Input '{s}' is not a string, bytes, or bytearray.")
        return None

def edit_field(tk_root, word, var, row_v, max_len):
    vcmd=(root.register(validate_entry(max_len)), "%P")
    tk_root[0].Label(tk_root[1], text = word).grid(column=0, row=row_v)
    tk_root[0].Entry(tk_root[1], textvariable = var,validate="key", validatecommand=vcmd, font=('calibre',10,'normal')).grid(column=1, row=row_v)
     
def checkbox(root, edit_var):
    tk.Checkbutton(root, text="Edit Mode", variable= edit_var, command=toggle_edit).grid(column=0, row=4)

def validate_entry(max_length):
    def validator(new_value):
        return(new_value.isdigit() or new_value == "") and len(new_value) <= max_length
    return validator

if __name__ == "__main__":

    root = tk.Tk()
    root.title("Countdown")
    day_var = tk.StringVar()
    month_var = tk.StringVar()
    year_var = tk.StringVar()
    time_var = tk.StringVar(value="1000")
    edit_var = tk.BooleanVar(value=True)


    def toggle_edit():
        for widget in root.grid_slaves():
            widget.grid_forget()
       
        if edit_var.get():
            tk_root = (tk, root) 
            edit_field(tk_root, "Day", day_var,0, 2)
            edit_field(tk_root, "Month", month_var, 1, 2)
            edit_field(tk_root, "Year", year_var, 2, 4)
           # edit_field(tk_root, "Update Interval", time_var, 3, 6)
            checkbox(root, edit_var)
        else:
            now= datetime.now()
            countdown = datetime(safe_int_conversion(year_var.get()), safe_int_conversion(month_var.get()), safe_int_conversion(day_var.get()),0,0)
            total = countdown-now
            tk.Label(root, text=str(total).split(".")[0]).grid(column=0, row=0)
            checkbox(root, edit_var)
            root.after(safe_int_conversion(time_var.get()), toggle_edit)
    toggle_edit()
    root.mainloop()





