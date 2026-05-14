import tkinter as tk
from tkinter import messagebox

def remind():
    """Display the stretch reminder and schedule the next one."""
    # Create a temporary root for the message box
    root = tk.Tk()
    root.withdraw()
    messagebox.showinfo("Stretch & Stand", "Time to stretch! Take a short break and move around.")
    root.destroy()
    
    # Schedule the next reminder after 30 minutes (1,800,000 ms)
    # We use a persistent root for the timer
    start_timer()

def start_timer():
    """Wait for 30 minutes then trigger the reminder."""
    root = tk.Tk()
    root.withdraw()
    # 30 minutes = 1,800,000 milliseconds
    root.after(1800000, lambda: [root.destroy(), remind()])
    root.mainloop()

if __name__ == "__main__":
    print("Stretch & Stand reminder started. Next reminder in 30 minutes.")
    # Initial wait
    start_timer()
