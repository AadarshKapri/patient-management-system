import sqlite3
import tkinter as tk
from tkinter import messagebox

# Database Setup
conn = sqlite3.connect('hospital.db')
c = conn.cursor()
c.execute('''
CREATE TABLE IF NOT EXISTS patients (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    gender TEXT,
    disease TEXT
)
''')  
conn.commit()

def add_patient():
    name = name_var.get()
    age = age_var.get()
    gender = gender_var.get()
    disease = disease_var.get()
    
    if name and age and gender and disease:
        if not age.isdigit():
            messagebox.showwarning("Error!", "Age must be a number.")
            return
        c.execute('INSERT INTO patients (name, age, gender, disease) VALUES (?, ?, ?, ?)',
                  (name, age, gender, disease))
        conn.commit()
        messagebox.showinfo("Success", "Patient added successfully!")
        name_var.set("")
        age_var.set("")
        gender_var.set("")
        disease_var.set("")
        display_patients()
    else:
        messagebox.showwarning("Error!", "Please fill all fields.")

def display_patients():
    patient_list.delete(0, tk.END)
    c.execute('SELECT * FROM patients')
    for row in c.fetchall():
        patient_list.insert(tk.END, row)

def remove_patient():
    selected = patient_list.curselection()
    if not selected:
        messagebox.showwarning("Selection Error", "Please select a patient to remove.")
        return
    item = patient_list.get(selected[0])
    patient_id = item[0]  
    confirm = messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete patient ID {patient_id}?")
    if confirm:
        c.execute('DELETE FROM patients WHERE id = ?', (patient_id,))
        conn.commit()
        messagebox.showinfo("Success", "Patient removed successfully!")
        display_patients()

# GUI Setup
root = tk.Tk()
root.title("Hospital Patient Management System")

# Input Fields
name_var = tk.StringVar()
age_var = tk.StringVar()
gender_var = tk.StringVar()
disease_var = tk.StringVar()

tk.Label(root, text="Name").grid(row=0, column=0)
tk.Entry(root, textvariable=name_var).grid(row=0, column=1)

tk.Label(root, text="Age").grid(row=1, column=0)
tk.Entry(root, textvariable=age_var).grid(row=1, column=1)

tk.Label(root, text="Gender").grid(row=2, column=0)
tk.Entry(root, textvariable=gender_var).grid(row=2, column=1)

tk.Label(root, text="Disease").grid(row=3, column=0)
tk.Entry(root, textvariable=disease_var).grid(row=3, column=1)

tk.Button(root, text="Add Patient", command=add_patient).grid(row=4, column=0, columnspan=1)
tk.Button(root, text="Remove Patient", command=remove_patient).grid(row=4, column=1, columnspan=1)

# Listbox to display patients
patient_list = tk.Listbox(root, width=50)
patient_list.grid(row=5, column=0, columnspan=2)
display_patients()

root.mainloop()
conn.close()  # Good practice to close connection
