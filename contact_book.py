import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Contact Book")
root.geometry("700x500")
root.resizable(False, False)

contacts = []

def add_contact():
    name = name_entry.get()
    phone = phone_entry.get()
    email = email_entry.get()
    address = address_entry.get()

    if name == "" or phone == "":
        messagebox.showwarning("Warning", "Name and Phone are required!")
        return

    contacts.append([name, phone, email, address])
    messagebox.showinfo("Success", "Contact Added Successfully!")
    clear_fields()
    display_contacts()

def display_contacts():
    listbox.delete(0, tk.END)
    for contact in contacts:
        listbox.insert(tk.END, contact[0] + " - " + contact[1])

def search_contact():
    search = search_entry.get().lower()
    listbox.delete(0, tk.END)
    for contact in contacts:
        if search in contact[0].lower() or search in contact[1]:
            listbox.insert(tk.END, contact[0] + " - " + contact[1])

def delete_contact():
    selected = listbox.curselection()
    if not selected:
        messagebox.showwarning("Warning", "Select a contact to delete")
        return
    index = selected[0]
    del contacts[index]
    display_contacts()
    messagebox.showinfo("Deleted", "Contact Deleted Successfully!")

def update_contact():
    selected = listbox.curselection()
    if not selected:
        messagebox.showwarning("Warning", "Select a contact to update")
        return

    index = selected[0]
    contacts[index] = [
        name_entry.get(),
        phone_entry.get(),
        email_entry.get(),
        address_entry.get()
    ]
    display_contacts()
    messagebox.showinfo("Updated", "Contact Updated Successfully!")

def select_contact(event):
    selected = listbox.curselection()
    if selected:
        index = selected[0]
        contact = contacts[index]

        name_entry.delete(0, tk.END)
        phone_entry.delete(0, tk.END)
        email_entry.delete(0, tk.END)
        address_entry.delete(0, tk.END)

        name_entry.insert(tk.END, contact[0])
        phone_entry.insert(tk.END, contact[1])
        email_entry.insert(tk.END, contact[2])
        address_entry.insert(tk.END, contact[3])

def clear_fields():
    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    address_entry.delete(0, tk.END)

tk.Label(root, text="Contact Book", font=("Arial", 20, "bold")).pack(pady=10)

frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text="Name").grid(row=0, column=0, padx=10, pady=5)
name_entry = tk.Entry(frame, width=30)
name_entry.grid(row=0, column=1)

tk.Label(frame, text="Phone").grid(row=1, column=0, padx=10, pady=5)
phone_entry = tk.Entry(frame, width=30)
phone_entry.grid(row=1, column=1)

tk.Label(frame, text="Email").grid(row=2, column=0, padx=10, pady=5)
email_entry = tk.Entry(frame, width=30)
email_entry.grid(row=2, column=1)

tk.Label(frame, text="Address").grid(row=3, column=0, padx=10, pady=5)
address_entry = tk.Entry(frame, width=30)
address_entry.grid(row=3, column=1)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Add", width=12, command=add_contact).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Update", width=12, command=update_contact).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Delete", width=12, command=delete_contact).grid(row=0, column=2, padx=5)
tk.Button(btn_frame, text="Clear", width=12, command=clear_fields).grid(row=0, column=3, padx=5)

search_frame = tk.Frame(root)
search_frame.pack(pady=10)

tk.Label(search_frame, text="Search").grid(row=0, column=0, padx=5)
search_entry = tk.Entry(search_frame, width=30)
search_entry.grid(row=0, column=1, padx=5)
tk.Button(search_frame, text="Search", command=search_contact).grid(row=0, column=2, padx=5)
tk.Button(search_frame, text="Show All", command=display_contacts).grid(row=0, column=3, padx=5)

listbox = tk.Listbox(root, width=60, height=10)
listbox.pack(pady=10)
listbox.bind("<<ListboxSelect>>", select_contact)

root.mainloop()