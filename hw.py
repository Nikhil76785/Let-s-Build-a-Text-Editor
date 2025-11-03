from tkinter import *
from tkinter import messagebox

def calculate_ci():
    p = float(principal_entry.get())
    r = float(rate_entry.get())
    t = float(time_entry.get())
    amount = p * ((1 + r / 100) ** t)
    ci = amount - p
    messagebox.showinfo("Result", f"Compound Interest = {ci}\nTotal Amount = {amount}")

root = Tk()
root.title("Compound Interest Calculator")
root.geometry("300x250")

prin_lbl = Label(root, text="Principal:")
prin_lbl.pack()
principal_entry = Entry(root)
principal_entry.pack()

rate_lbl = Label(root, text="Rate (%):")
rate_lbl.pack()
rate_entry = Entry(root)
rate_entry.pack()

time_lbl = Label(root, text="Time (years):")
time_lbl.pack()
time_entry = Entry(root)
time_entry.pack()

btn = Button(root, text="Calculate", command=calculate_ci)
btn.pack(pady=10)
res_label = Label(root, text="")
res_label.pack(pady=10)

root.mainloop()