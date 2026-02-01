import tkinter as tk
from tkinter import messagebox

def calculate_bmi():
    try:
        h = height_entry.get().strip()
        w = weight_entry.get().strip()

        if not h or not w:
            messagebox.showerror("Error", "Enter all values")
            return

        height_cm = float(h)
        weight_kg = float(w)

        if height_cm <= 0 or weight_kg <= 0:
            messagebox.showerror("Error", "Values must be greater than zero")
            return

        height_m = height_cm / 100
        bmi = round(weight_kg / (height_m ** 2), 1)

        if bmi < 18.5:
            status, color = "Underweight", "#F59E0B"
        elif bmi < 25:
            status, color = "Normal", "#22C55E"
        elif bmi < 30:
            status, color = "Overweight", "#FB923C"
        else:
            status, color = "Obese", "#EF4444"

        bmi_value.config(text=bmi)
        bmi_status.config(text=status, fg=color)

    except ValueError:
        messagebox.showerror("Error", "Invalid number")

# ---------------- WINDOW ----------------

root = tk.Tk()
root.title("BMI Calculator")
root.geometry("600x600")
root.resizable(False, False)
root.configure(bg="#F3F4F6")

# ---------------- CONTAINER ----------------

frame = tk.Frame(root, bg="white", bd=2, relief="ridge")
frame.place(relx=0.5, rely=0.5, anchor="center", width=420, height=500)

# ---------------- UI ----------------

tk.Label(frame, text="BMI Calculator",
         font=("Arial", 22, "bold"),
         bg="white").pack(pady=15)

tk.Label(frame, text="Height (cm)",
         font=("Arial", 14),
         bg="white").pack(pady=(10, 2))

height_entry = tk.Entry(frame, font=("Arial", 14), justify="center")
height_entry.pack(pady=6)

tk.Label(frame, text="Weight (kg)",
         font=("Arial", 14),
         bg="white").pack(pady=(10, 2))

weight_entry = tk.Entry(frame, font=("Arial", 14), justify="center")
weight_entry.pack(pady=6)

tk.Button(frame, text="Calculate BMI",
          font=("Arial", 14, "bold"),
          bg="#4ADE80",
          fg="white",
          activebackground="#22C55E",
          command=calculate_bmi).pack(pady=20)

tk.Label(frame, text="Your BMI",
         font=("Arial", 14),
         bg="white").pack()

bmi_value = tk.Label(frame, text="--",
                     font=("Arial", 36, "bold"),
                     bg="white")
bmi_value.pack(pady=10)

bmi_status = tk.Label(frame, text="",
                      font=("Arial", 18, "bold"),
                      bg="white")
bmi_status.pack()

root.mainloop()
