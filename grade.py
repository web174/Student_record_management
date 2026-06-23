import tkinter as tk
from tkinter import ttk, messagebox

students = []



# Grade Function
def calculate_grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 50:
        return "D"
    else:
        return "Fail"



# Add Student
def add_student():
    try:
        name = name_entry.get()

        marks = [
            float(sub1.get()),
            float(sub2.get()),
            float(sub3.get()),
            float(sub4.get()),
            float(sub5.get())
        ]

        if not name:
            messagebox.showerror("Error", "Enter student name")
            return

        avg = sum(marks) / 5
        grade = calculate_grade(avg)

        students.append({
            "name": name,
            "marks": marks,
            "average": round(avg, 2),
            "grade": grade
        })
        refresh_table()
        clear_fields()

        messagebox.showinfo(
            "Success",
            f"Student Added\nAverage: {avg:.2f}\nGrade: {grade}"
        )

    except:
        messagebox.showerror("Error", "Enter valid marks")



# Refresh Table
def refresh_table():
    for row in tree.get_children():
        tree.delete(row)

    for student in students:
        tree.insert(
            "",
            "end",
            values=(
                student["name"],
                student["average"],
                student["grade"]
            )
        )



# Search Student
def search_student():
    search_name = name_entry.get().lower()

    for student in students:
        if student["name"].lower() == search_name:
            messagebox.showinfo(
                "Student Found",
                f"Name: {student['name']}\n"
                f"Average: {student['average']}\n"
                f"Grade: {student['grade']}"
            )
            return

    messagebox.showerror("Not Found", "Student not found")


# Delete Student
def delete_student():
    search_name = name_entry.get().lower()

    for student in students:
        if student["name"].lower() == search_name:
            students.remove(student)
            refresh_table()
            messagebox.showinfo("Deleted", "Student Deleted Successfully")
            return

    messagebox.showerror("Error", "Student not found")

# Update Student
def update_student():
    search_name = name_entry.get().lower()

    try:
        marks = [
            float(sub1.get()),
            float(sub2.get()),
            float(sub3.get()),
            float(sub4.get()),
            float(sub5.get())
        ]

        avg = sum(marks) / 5
        grade = calculate_grade(avg)

        for student in students:
            if student["name"].lower() == search_name:

                student["marks"] = marks
                student["average"] = round(avg, 2)
                student["grade"] = grade

                refresh_table()
                clear_fields()

                messagebox.showinfo(
                    "Updated",
                    f"Student Updated Successfully\n"
                    f"Average: {avg:.2f}\n"
                    f"Grade: {grade}"
                )
                return

        messagebox.showerror("Error", "Student not found")

    except:
        messagebox.showerror("Error", "Enter valid marks")

# Class Topper
def topper():
    if not students:
        return

    top = max(students, key=lambda x: x["average"])

    messagebox.showinfo(
        "Class Topper",
        f"Name: {top['name']}\n"
        f"Average: {top['average']}\n"
        f"Grade: {top['grade']}"
    )



# Statistics
def statistics():
    if not students:
        return

    averages = [s["average"] for s in students]

    stats = (
        f"Total Students: {len(students)}\n"
        f"Highest Average: {max(averages)}\n"
        f"Lowest Average: {min(averages)}\n"
        f"Class Average: {sum(averages)/len(averages):.2f}"
    )

    messagebox.showinfo("Statistics", stats)


# Clear Fields
def clear_fields():
    name_entry.delete(0, tk.END)
    for box in [sub1, sub2, sub3, sub4, sub5]:
        box.delete(0, tk.END)

# Button Style Helper
def make_button(parent, text, bg, command, col):
    btn = tk.Button(
        parent,
        text=text,
        bg=bg,
        fg="Black",                  
        activebackground=bg,
        activeforeground="white",    
        font=("Arial", 10, "bold"),  
        relief="flat",               
        padx=12,
        pady=6,
        cursor="hand2",
        command=command
    )
    btn.grid(row=0, column=col, padx=6)
    return btn

# GUI Window
root = tk.Tk()
root.title("Student Management System")
root.geometry("900x640")
root.configure(bg="#f4f6f9")


# Welcome Card
welcome_frame = tk.Frame(
    root,
    bg="#234a91",
    padx=30,
    pady=25
)
welcome_frame.pack(fill="x", padx=20, pady=20)

# Main Heading
teacher_name = "Respected Teacher"  
title = tk.Label(
    welcome_frame,
    text=f"Hello, {teacher_name}👋",
    font=("Arial", 24, "bold"),
    bg="#234a91",
    fg="white"
)
title.pack(anchor="w")

# Subtitle
subtitle = tk.Label(
    welcome_frame,
    text="Welcome back! Here's what's happening in your school today.",
    font=("Arial", 12),
    bg="#234a91",
    fg="#d9e3f0"
)
subtitle.pack(anchor="w", pady=(15, 5))

# Quote
quote = tk.Label(
    welcome_frame,
    text='"Education is the most powerful weapon which you can use to change the world."',
    font=("Arial", 12, "italic"),
    bg="#234a91",
    fg="white"
)
quote.pack(anchor="w")


# Main Title
title = tk.Label(
    root,
    text="🎓 Student Management System",
    font=("Arial", 20, "bold"),
    bg="#f4f6f9",
    fg="#1f4e79"
)
title.pack(pady=(4, 12))


# Input Form
frame = tk.Frame(root, bg="#f4f6f9")
frame.pack()

tk.Label(
    frame,
    text="Student Name",
    bg="#f4f6f9",
    font=("Arial", 10)
).grid(row=0, column=0, sticky="e", padx=8, pady=4)

name_entry = tk.Entry(frame, width=25, font=("Arial", 10))
name_entry.grid(row=0, column=1, pady=4)

labels = ["Marks of Subject 1", "Marks of Subject 2", "Marks of Subject 3", "Marks of Subject 4", "Marks of Subject 5"]
entries = []

for i, label in enumerate(labels):
    tk.Label(
        frame,
        text=label,
        bg="#f4f6f9",
        font=("Arial", 10)
    ).grid(row=i+1, column=0, sticky="e", padx=8, pady=4)

    e = tk.Entry(frame, width=25, font=("Arial", 10))
    e.grid(row=i+1, column=1, pady=4)
    entries.append(e)

sub1, sub2, sub3, sub4, sub5 = entries


# Buttons   All using make_button for consistent visible text
button_frame = tk.Frame(root, bg="#f4f6f9")
button_frame.pack(pady=20)

make_button(button_frame, "Add Student", "#28a745", add_student, 0)
make_button(button_frame, "Search", "#007bff", search_student, 1)
make_button(button_frame, "Update", "#17a2b8", update_student, 2)
make_button(button_frame, "Delete", "#dc3545", delete_student, 3)
make_button(button_frame, "Topper", "#e67e00", topper, 4)
make_button(button_frame, "Statistics", "#6f42c1", statistics, 5)

# Table
style = ttk.Style()
style.configure(
    "Treeview.Heading",
    font=("Arial", 10, "bold"),
    foreground="#1f4e79"
)
style.configure(
    "Treeview",
    font=("Arial", 10),
    rowheight=28
)

tree = ttk.Treeview(
    root,
    columns=("Name", "Average", "Grade"),
    show="headings"
)

tree.heading("Name",    text="Student Name")
tree.heading("Average", text="Average Marks")
tree.heading("Grade",   text="Grade")

tree.column("Name",    width=320, anchor="center")
tree.column("Average", width=200, anchor="center")
tree.column("Grade",   width=200, anchor="center")

tree.pack(fill="both", expand=True, padx=20, pady=10)

def select_student(event):
    selected = tree.focus()

    if selected:
        values = tree.item(selected, "values")
        student_name = values[0]

        for student in students:
            if student["name"] == student_name:

                clear_fields()

                name_entry.insert(0, student["name"])

                sub1.insert(0, student["marks"][0])
                sub2.insert(0, student["marks"][1])
                sub3.insert(0, student["marks"][2])
                sub4.insert(0, student["marks"][3])
                sub5.insert(0, student["marks"][4])

                break

tree.bind("<ButtonRelease-1>", select_student)

root.mainloop()