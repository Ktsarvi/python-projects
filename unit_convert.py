import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title('Unit converter')

#fields = ['Celcius to Kelvin', 'Kilometers to Miles']
#combobox = ttk.Combobox(values=fields)
#combobox.pack(anchor='center', padx=6, pady=6)
#combobox.set('Celcius to Kelvin')

#ttk.Label(text='Temperature')
#label.pack(anchor='nw', fill='x', padx=5, pady=5)

def validate_input(new_value):
    if new_value == "":  
        return True
    try:
        float(new_value)  
        return True
    except ValueError:
        return False

def convert_to_kelvin():
    try:
        number = float(entry1.get())  
        result = number + 273  
        entry2.delete(0, tk.END)  
        entry2.insert(0, str(result))  
    except ValueError:
        entry2.delete(0, tk.END)  
        entry2.insert(0, "Invalid Input")
        
def convert_to_miles():
    try:
        number = float(entry1.get())  
        result = number * 1.6 
        entry2.delete(0, tk.END)  
        entry2.insert(0, str(result))  
    except ValueError:
        entry2.delete(0, tk.END)  
        entry2.insert(0, "Invalid Input")      
        
        


#convert_button = ttk.Button(root, text="Convert to Kelvin", command=convert_to_kelvin)
#convert_button.pack(pady=10)

convert_button2 = ttk.Button(root, text="Convert to Miles", command=convert_to_miles)
convert_button2.pack(pady=10)

#convert_button = ttk.Button(root, text="Convert to Kelvin", command=convert_to_kelvin)
#convert_button.pack(pady=10)

entry1 = tk.Entry(root, width=20, font=("Arial", 18), borderwidth=5, justify='right')
#entry1 = ttk.Label(text='', anchor=tk.CENTER)
entry1.pack(pady=10, padx=10)

entry2 = tk.Entry(root, width=20, font=("Arial", 18), borderwidth=5, justify='right')
entry2.pack(pady=10, padx=10)

convert_button = ttk.Button(root, text="Convert to Kelvin", command=convert_to_kelvin)
convert_button.pack(pady=10)

root.mainloop()