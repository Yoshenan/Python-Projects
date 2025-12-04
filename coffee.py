import tkinter as tk
from tkinter import messagebox


class Coffee:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class Order:
    def __init__(self):
        self.items = []

    def add_item(self, coffee):
        self.items.append(coffee)

    def total(self):
        return sum(item.price for item in self.items)

    def clear(self):
        self.items.clear()


class CoffeeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("☕ Coffee Ordering App")
        self.root.geometry("400x400")
        self.root.config(bg="#fefae0")

        # Coffee Menu
        self.menu = [
            Coffee("Espresso", 2.5),
            Coffee("Cappuccino", 2),
            Coffee("Black Coffee", 1.5),
            Coffee("White Coffee", 0.5),
            Coffee("Latte", 3),
        
        ]

        self.order = Order()

        # Title
        tk.Label(root, text="☕ Coffee Menu ☕", font=("Arial", 16, "bold"), bg="#fefae0").pack(pady=10)

        # Buttons for each coffee
        for coffee in self.menu:
            tk.Button(
                root,
                text=f"{coffee.name} - ${coffee.price:.2f}",
                command=lambda c=coffee: self.add_to_order(c),
                width=25,
                height=2,
                bg="#f0c674",
            ).pack(pady=5)

        # Action buttons
        tk.Button(root, text="View Order", command=self.show_order, bg="#81a1c1", width=20, height=2).pack(pady=10)
        tk.Button(root, text="Checkout", command=self.checkout, bg="#a3be8c", width=20, height=2).pack(pady=5)
        tk.Button(root, text="Track Order", command=self.track_order, bg="#ebcb8b", width=20, height=2).pack(pady=5)
    def add_to_order(self, coffee):
        self.order.add_item(coffee)
        messagebox.showinfo("Added", f"{coffee.name} added to your order!")

    def show_order(self):
        if not self.order.items:
            messagebox.showinfo("Order", "No items in your order.")
            return

        order_details = "\n".join(
            [f"{i+1}. {item.name} - ${item.price:.2f}" for i, item in enumerate(self.order.items)]
        )
        order_details += f"\n\nTotal: ${self.order.total():.2f}"
        messagebox.showinfo("Your Order", order_details)

    def track_order(self):
       track_window = tk.Toplevel(self.root)
       track_window.title("Order Tracking")
       track_window.geometry("300x200")
       track_window.config(bg="#eceff4")

       status_list = ["Received", "Brewing ", "Delivered"]
       status_label = tk.Label(track_window, text="Order Status: Received", font=("Arial", 12), bg="#eceff4")
       status_label.pack(pady=30)

       def update_status(idx = 0):

        if idx<len(status_list):
          status_label.config(text=f"Order Status: {status_list[idx]}")
          track_window.after(2000, update_status, idx +1)

       update_status()

    def checkout(self):
        if not self.order.items:
            messagebox.showwarning("Empty", "Your cart is empty!")
            return

        # Open a receipt window
        receipt_window = tk.Toplevel(self.root)
        receipt_window.title("🧾 Receipt")
        receipt_window.geometry("350x350")
        receipt_window.config(bg="white")

        tk.Label(receipt_window, text="Coffee Shop Receipt", font=("Arial", 14, "bold"), bg="white").pack(pady=10)

        # Receipt details
        receipt_text = tk.Text(receipt_window, wrap=tk.WORD, width=35, height=12, font=("Courier", 12))
        receipt_text.pack(padx=10, pady=10)

        for i, item in enumerate(self.order.items, 1):
            receipt_text.insert(tk.END, f"{i}. {item.name:<15} ${item.price:.2f}\n")

        receipt_text.insert(tk.END, f"\nTotal: ${self.order.total():.2f}\n")
        receipt_text.config(state="disabled")  # make it read-only

        # Confirm button
        def confirm_order():
            messagebox.showinfo("Order Confirmed", "Your order has been placed!")
            self.order.clear()
            receipt_window.destroy()

        tk.Button(receipt_window, text="Confirm Order", bg="#a3be8c", command=confirm_order).pack(pady=5)
        tk.Button(receipt_window, text="Cancel", bg="#bf616a", command=receipt_window.destroy).pack(pady=5)


def main():
    root = tk.Tk(),
    app = CoffeeApp(root),
    root.mainloop(),


if __name__ == "__main__":
    main()

