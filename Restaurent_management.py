from tkinter import *
import time
import random
from datetime import date
from tkinter import messagebox

# ------------------- PRICE LIST WINDOW -------------------
def price():
    roo = Tk()
    roo.geometry("400x300")
    roo.title("Price List")

    Label(roo, font=('Arial', 15, 'bold'), text="ITEM", fg="black").grid(row=0, column=0, padx=20)
    Label(roo, font=('Arial', 15, 'bold'), text="PRICE", fg="black").grid(row=0, column=1, padx=20)

    items = [
        ("Drink", 10),
        ("Burger King", 30),
        ("Cherry", 15),
        ("Nacho Fries", 20),
        ("Pizza", 30),
        ("Biscuits", 10),
        ("Roll", 10),
        ("Tea", 5)
    ]
    for i, (item, price) in enumerate(items, start=1):
        Label(roo, font=('Arial', 14), text=item, fg="#ED420B").grid(row=i, column=0)
        Label(roo, font=('Arial', 14), text=str(price), fg="#ED420B").grid(row=i, column=1)

    roo.mainloop()

# ------------------- MAIN FUNCTIONS -------------------
def clear_text():
    text.delete(1.0, END)

def quit_fun():
    root.destroy()

def total():
    try:
        price1 = int(drinkE.get() or 0)
        price2 = int(burger_kingE.get() or 0)
        price3 = int(cherry.get() or 0)
        price4 = int(nacho_fries.get() or 0)
        price5 = int(pizza.get() or 0)
        price6 = int(biscuits.get() or 0)
        price7 = int(roll.get() or 0)
        price8 = int(tea.get() or 0)

        # Prices per item
        p1 = price1 * 10
        p2 = price2 * 30
        p3 = price3 * 15
        p4 = price4 * 20
        p5 = price5 * 30
        p6 = price6 * 10
        p7 = price7 * 10
        p8 = price8 * 5

        # Cost
        cost = p1 + p2 + p3 + p4 + p5 + p6 + p7 + p8
        p1_label.config(text=str(cost))

        # Service Tax
        service_charge = cost / 20
        p2_label.config(text=str(round(service_charge, 2)))

        # Tax
        tax_charge = int(cost / 3)
        p3_label.config(text=str(tax_charge))

        # Sub Total
        sub_total = cost
        p4_label.config(text=str(sub_total))

        # Total
        total_val = cost + service_charge + tax_charge
        p5_label.config(text=str(round(total_val, 2)))

        # Order Number
        num = random.randint(1, 10000)
        order_label.config(text=str(num))

    except Exception as e:
        messagebox.showerror("Error", f"Invalid input! {e}")

def reset():
    for entry in [drinkE, burger_kingE, cherry, nacho_fries, pizza, biscuits, roll, tea]:
        entry.delete(0, END)
    for lbl in [p1_label, p2_label, p3_label, p4_label, p5_label, order_label]:
        lbl.config(text="")

def clock():
    current = time.strftime("%H:%M:%S")
    label1.config(text=current)
    root.after(1000, clock)

# ------------------- MAIN WINDOW -------------------
root = Tk()
root.geometry("1000x700")
root.title("Hotel Management System")

heading1 = Label(root, text="Hotel Management", font="arial 30 bold", fg="#fc5a03")
heading1.place(x=350, y=10)
heading2 = Label(root, text="PYTHON RESTAURANT", font="arial 18 bold", fg="#fc5a03")
heading2.place(x=400, y=80)

frame1 = Frame(root, height=420, width=330, bd=10, bg="#ED420B", relief=SUNKEN)
frame1.place(x=40, y=140)
frame2 = Frame(root, height=420, width=330, bd=10, bg="#33A9CE", relief=SUNKEN)
frame2.place(x=380, y=140)
frame3 = Frame(root, height=100, width=670, bd=10, bg="#ED420B", relief=SUNKEN)
frame3.place(x=40, y=565)
cal_frame = Frame(root, height=500, width=450, bd=10, relief=SUNKEN)
cal_frame.place(x=750, y=150)
frame_time = Frame(root, height=200, width=200, bd=10, relief=SUNKEN)
frame_time.place(x=100, y=50)

# Price Output Labels
p1_label = Label(frame2, font="arial 14 bold", bg="#33A9CE")
p1_label.place(x=200, y=80)
p2_label = Label(frame2, font="arial 14 bold", bg="#33A9CE")
p2_label.place(x=200, y=120)
p3_label = Label(frame2, font="arial 14 bold", bg="#33A9CE")
p3_label.place(x=200, y=160)
p4_label = Label(frame2, font="arial 14 bold", bg="#33A9CE")
p4_label.place(x=200, y=200)
p5_label = Label(frame2, font="arial 14 bold", bg="#33A9CE")
p5_label.place(x=200, y=240)
order_label = Label(frame2, font="arial 14 bold", bg="#33A9CE")
order_label.place(x=200, y=40)

# Text Box
text = Text(root, height=10, width=25, bd=10, font="arial 10")
text.insert(END, "Enter Text Here")
text.place(x=750, y=500)

# Time
label1 = Label(frame_time, font="arial 20 bold", bg="black", fg="#ED420B")
label1.grid(row=0, column=0)
clock()

# Buttons
Button(frame3, text="Price", command=price, font="arial 15 bold", bd=10).place(x=80, y=10)
Button(frame3, text="Total", command=total, font="arial 15 bold", bd=10).place(x=210, y=10)
Button(frame3, text="Reset", command=reset, font="arial 15 bold", bd=10).place(x=350, y=10)
Button(frame3, text="Quit", command=quit_fun, font="arial 15 bold", bd=5).place(x=500, y=10)
Button(root, text="Clear", command=clear_text, font="arial 10 bold", bd=10).place(x=760, y=450)

# Payment Labels
Label(frame2, text="Order Number", font="arial 12 bold", bg="#33A9CE").place(x=10, y=40)
Label(frame2, text="Cost", font="arial 12 bold", bg="#33A9CE").place(x=10, y=80)
Label(frame2, text="Service Cost", font="arial 12 bold", bg="#33A9CE").place(x=10, y=120)
Label(frame2, text="Tax", font="arial 12 bold", bg="#33A9CE").place(x=10, y=160)
Label(frame2, text="Sub Total", font="arial 12 bold", bg="#33A9CE").place(x=10, y=200)
Label(frame2, text="Total", font="arial 12 bold", bg="#33A9CE").place(x=10, y=240)

# Entry Fields
drinkE = Entry(frame1, bd=3)
burger_kingE = Entry(frame1, bd=3)
cherry = Entry(frame1, bd=3)
nacho_fries = Entry(frame1, bd=3)
pizza = Entry(frame1, bd=3)
biscuits = Entry(frame1, bd=3)
roll = Entry(frame1, bd=3)
tea = Entry(frame1, bd=3)

entries = [drinkE, burger_kingE, cherry, nacho_fries, pizza, biscuits, roll, tea]
labels = ["Drink", "Burger King", "Cherry", "Nacho Fries", "Pizza", "Biscuits", "Roll", "Tea"]

for i, (lbl, ent) in enumerate(zip(labels, entries)):
    Label(frame1, text=lbl, font="arial 12 bold", bg="#ED420B").place(x=10, y=35 + i*45)
    ent.place(x=130, y=35 + i*45)

# ------------------- CALCULATOR -------------------
val = ""
A = 0
operator = ""
data = StringVar()

def btn_click(num):
    global val
    val += str(num)
    data.set(val)

def btn_op(op):
    global A, operator, val
    A = int(val)
    operator = op
    val += op
    data.set(val)

def btn_clear():
    global val, A, operator
    val = ""
    A = 0
    operator = ""
    data.set("")

def result():
    global A, operator, val
    try:
        B = int(val.split(operator)[1])
        if operator == "+":
            C = A + B
        elif operator == "-":
            C = A - B
        elif operator == "*":
            C = A * B
        elif operator == "/":
            if B == 0:
                messagebox.showerror("Error", "Division by 0 not allowed.")
                btn_clear()
                return
            C = A / B
        data.set(str(C))
        val = str(C)
    except:
        messagebox.showerror("Error", "Invalid calculation")

lbl = Label(cal_frame, anchor=SE, font=("Verdana", 20), textvariable=data, background="#ffffff", fg="#000000")
lbl.pack(expand=True, fill="both")

buttons = [
    ["1", "2", "3", "+"],
    ["4", "5", "6", "-"],
    ["7", "8", "9", "*"],
    ["C", "0", "=", "/"]
]

for row in buttons:
    frame = Frame(cal_frame)
    frame.pack(expand=True, fill="both")
    for btn in row:
        if btn.isdigit():
            Button(frame, text=btn, font=("Verdana", 22), relief=GROOVE, border=0, command=lambda x=btn: btn_click(x)).pack(side=LEFT, expand=True, fill="both")
        elif btn in ["+", "-", "*", "/"]:
            Button(frame, text=btn, font=("Verdana", 22), relief=GROOVE, border=0, command=lambda x=btn: btn_op(x)).pack(side=LEFT, expand=True, fill="both")
        elif btn == "C":
            Button(frame, text=btn, font=("Verdana", 22), relief=GROOVE, border=0, command=btn_clear).pack(side=LEFT, expand=True, fill="both")
        elif btn == "=":
            Button(frame, text=btn, font=("Verdana", 22), relief=GROOVE, border=0, command=result).pack(side=LEFT, expand=True, fill="both")

root.mainloop()
