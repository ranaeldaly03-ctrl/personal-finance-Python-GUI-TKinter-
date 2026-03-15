#entery ---> input : amount_entry
#optional menu  ---> choose type : category_menu
#button   ---> add    : add_btn
#list box   --> display all  : listbox
#label  ---> display the rest  : balance_label

import tkinter as tk
from tkinter import ttk

window = tk.Tk()
window.title("Finance Tracker💸")
window.geometry("400x450")
window.config(bg="#f7d9c3")

balance = 0 


#transaction function
def add_transaction():
    global balance

    amount = amount_entry.get()
    cat = category_var.get()

    if amount != "":
        amount = float(amount)
        if cat == "Income":
            balance += amount
            text = f'Income + {amount}'
        else:
            balance -= amount
            text = f'{cat} - {amount}'

        listbox.insert(tk.END, text)
        balance_label.config(text=f'Balance: {balance}')    #to change text
        amount_entry.delete(0, tk.END)        #clean input

#input
amount_label = tk.Label(window, bg="#f7d9c3", text="Amount:")
amount_label.pack()

amount_entry = tk.Entry(window,  bg="#b39c8c")
amount_entry.pack(pady=5)


#optional menu
category_var = tk.StringVar()
category_var.set("Food")
categories = ["Food", "Transport", "Shopping", "Bills", "Income"]
category_menu = tk.OptionMenu(window, category_var, *categories)
category_menu.config(bg="#581230", fg="#f7d9c3")
category_menu.pack(pady=5)


#add button
add_btn = tk.Button(window, text="Add Transaction", command=add_transaction, bg="#a67455", fg="#f7d9c3")
add_btn.pack(pady=10)


#listbox
listbox = tk.Listbox(window, width=40, height=12, bg="#b39c8c")
listbox.pack(pady=5)


#balance label
balance_label = tk.Label(window, text="Balance: 0", font=("Arial",12,"bold"), bg="#f7d9c3")
balance_label.pack(pady=5)


#run
window.mainloop()