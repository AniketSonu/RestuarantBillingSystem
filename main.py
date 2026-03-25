import tkinter as tk
from tkinter import messagebox
from datetime import datetime

users = {
    "Aniket": {"password": "Aniket", "role": "Admin"},
    "Sonu": {"password": "Sonu", "role": "Cashier"}
}

class LoginSystem:

    def __init__(self, root):

        self.root = root
        self.root.title("Restaurant Login")
        self.root.geometry("300x200")

        tk.Label(root, text="Username").pack()
        self.username = tk.Entry(root)
        self.username.pack()

        tk.Label(root, text="Password").pack()
        self.password = tk.Entry(root, show="*")
        self.password.pack()

        tk.Button(root, text="Login", command=self.login).pack(pady=10)

    def login(self):

        user = self.username.get()
        pwd = self.password.get()

        if user in users and users[user]["password"] == pwd:
            role = users[user]["role"]

            self.root.destroy()

            main = tk.Tk()
            RestaurantGUI(main, role)
            main.mainloop()

        else:
            messagebox.showerror("Error", "Invalid Login")


class RestaurantGUI:

    def __init__(self, root, role):

        self.root = root
        self.role = role
        self.root.title("Restaurant Billing System")
        self.root.geometry("850x600")

        self.menu = {
            "Burger": 120,
            "Pizza": 250,
            "Pasta": 180,
            "Sandwich": 100,
            "Coffee": 80,
            "Tea": 50,
            "Fries": 90,
            "Hotdog": 110,
            "Salad": 130,
            "Ice Cream": 70,
            "Milkshake": 120,
            "Donut": 60,
            "Chocolate": 40,
            "Soda": 60,
            "Smoothie": 150
        }

        self.order = {}
        self.sales = []
        self.history = []

        self.create_widgets()


    def create_widgets(self):

        tk.Label(self.root,text="Restaurant Billing System",font=("Arial",18,"bold")).pack()

        top = tk.Frame(self.root)
        top.pack(pady=10)

        tk.Label(top,text="Customer Name").grid(row=0,column=0)
        self.customer = tk.Entry(top)
        self.customer.grid(row=0,column=1)

        tk.Label(top,text="Table Number").grid(row=0,column=2)
        self.table = tk.Entry(top)
        self.table.grid(row=0,column=3)

        tk.Label(top,text="Search Menu").grid(row=1,column=0)
        self.search = tk.Entry(top)
        self.search.grid(row=1,column=1)

        tk.Button(top,text="Search",command=self.search_menu).grid(row=1,column=2)


        left = tk.Frame(self.root)
        left.pack(side="left",padx=20)

        tk.Label(left,text="Menu").pack()

        self.menu_list = tk.Listbox(left,width=25)
        self.menu_list.pack()

        for i in self.menu:
            self.menu_list.insert(tk.END,f"{i} - ₹{self.menu[i]}")

        tk.Label(left,text="Quantity").pack()

        self.qty = tk.Entry(left)
        self.qty.pack()

        tk.Button(left,text="Add",command=self.add_item).pack()


        right = tk.Frame(self.root)
        right.pack(side="right",padx=20)

        tk.Label(right,text="Order").pack()

        self.order_list = tk.Listbox(right,width=35)
        self.order_list.pack()

        tk.Button(right,text="Edit Quantity",command=self.edit_qty).pack(pady=3)

        tk.Button(right,text="Remove Item",command=self.remove_item).pack(pady=3)

        tk.Button(right,text="Generate Bill",command=self.generate_bill).pack(pady=3)

        tk.Button(right,text="Print Receipt",command=self.print_receipt).pack(pady=3)

        tk.Button(right,text="Order History",command=self.show_history).pack(pady=3)

        if self.role == "Admin":
            tk.Button(right,text="Daily Sales Report",
                      command=self.sales_report,
                      bg="orange").pack(pady=3)

        self.total_label = tk.Label(right,text="Total ₹0",font=("Arial",12))
        self.total_label.pack(pady=10)

    def search_menu(self):

        text = self.search.get().lower()

        self.menu_list.delete(0,tk.END)

        for item in self.menu:
            if text in item.lower():
                self.menu_list.insert(tk.END,f"{item} - ₹{self.menu[item]}")

    def add_item(self):

        try:
            index = self.menu_list.curselection()[0]
            qty = int(self.qty.get())
        except:
            messagebox.showerror("Error","Invalid selection")
            return

        item = self.menu_list.get(index).split(" - ")[0]

        if item in self.order:
            self.order[item]+=qty
        else:
            self.order[item]=qty

        self.update_order()


    def edit_qty(self):

        try:
            index = self.order_list.curselection()[0]
        except:
            return

        item = self.order_list.get(index).split(" x ")[0]

        new_qty = tk.simpledialog.askinteger("Edit Quantity","Enter new quantity")

        if new_qty:
            self.order[item]=new_qty

        self.update_order()


    def remove_item(self):

        try:
            index = self.order_list.curselection()[0]
        except:
            return

        item = self.order_list.get(index).split(" x ")[0]

        del self.order[item]

        self.update_order()

    def update_order(self):

        self.order_list.delete(0,tk.END)

        total = 0

        for item,qty in self.order.items():

            price = self.menu[item]
            sub = price*qty

            total+=sub

            self.order_list.insert(tk.END,f"{item} x {qty} = ₹{sub}")

        self.total_label.config(text=f"Total ₹{total}")



    def generate_bill(self):

        if not self.order:
            return

        total = sum(self.menu[i]*q for i,q in self.order.items())
        tax = total*0.05
        grand = total+tax

        bill = f"""
Customer : {self.customer.get()}
Table : {self.table.get()}

"""

        for i,q in self.order.items():
            bill += f"{i} x {q}\n"

        bill += f"""

Subtotal : {total}
Tax : {tax:.2f}

Total : {grand:.2f}
"""

        messagebox.showinfo("Bill",bill)

        self.sales.append(grand)
        self.history.append(bill)



    def print_receipt(self):

        if not self.history:
            return

        filename = f"receipt_{datetime.now().strftime('%H%M%S')}.txt"

        with open(filename,"w") as f:
            f.write(self.history[-1])

        messagebox.showinfo("Saved",f"Receipt saved as {filename}")



    def show_history(self):

        win = tk.Toplevel(self.root)

        text = tk.Text(win,width=60,height=20)
        text.pack()

        for i in self.history:
            text.insert(tk.END,i+"\n-------------\n")


    def sales_report(self):

        total_sales = sum(self.sales)

        messagebox.showinfo("Sales Report",
                            f"Total Orders: {len(self.sales)}\nTotal Sales: ₹{total_sales}")




root = tk.Tk()
LoginSystem(root)
root.mainloop()