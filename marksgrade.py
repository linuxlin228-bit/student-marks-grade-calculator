import tkinter as tk
from tkinter import messagebox

# ================= WINDOW =================

root = tk.Tk()
root.title("Student Marks & Grade Calculator")
root.geometry("500x620")
root.configure(bg="#0B1220")
root.resizable(False, False)

# ================= COLORS =================

BG = "#0B1220"
PANEL = "#172337"
INPUT_BG = "#24344B"
TEXT = "#F1F5F9"
MUTED = "#A5B4CC"
ACCENT = "#38BDF8"
BUTTON_BLUE = "#2563EB"
BUTTON_GREEN = "#059669"
SUCCESS = "#34D399"
ERROR = "#FB7185"

# ================= TITLE =================

tk.Label(
    root,
    text="STUDENT GRADE CALCULATOR",
    font=("Arial", 17, "bold"),
    bg=BG,
    fg=ACCENT
).pack(pady=(10, 2))

tk.Label(
    root,
    text="MARKS  •  RESULT  •  GRADE",
    font=("Arial", 9, "bold"),
    bg=BG,
    fg=MUTED
).pack(pady=(0, 8))

# ================= MAIN PANEL =================

main_frame = tk.Frame(
    root,
    bg=PANEL,
    padx=20,
    pady=8
)

main_frame.pack(padx=20, fill="x")

# ================= STUDENT NAME =================

tk.Label(
    main_frame,
    text="Student Name",
    font=("Arial", 10, "bold"),
    bg=PANEL,
    fg=TEXT
).pack(pady=2)

name_entry = tk.Entry(
    main_frame,
    font=("Arial", 11),
    width=25,
    justify="center",
    bg=INPUT_BG,
    fg=TEXT,
    insertbackground=TEXT,
    relief="flat"
)

name_entry.pack(ipady=4, pady=3)

# ================= SUBJECT MARKS =================

entries = []

for i in range(1, 6):

    tk.Label(
        main_frame,
        text=f"Subject {i} Marks",
        font=("Arial", 10, "bold"),
        bg=PANEL,
        fg=MUTED
    ).pack(pady=(3, 1))

    entry = tk.Entry(
        main_frame,
        font=("Arial", 11),
        width=18,
        justify="center",
        bg=INPUT_BG,
        fg=TEXT,
        insertbackground=TEXT,
        relief="flat"
    )

    entry.pack(ipady=3, pady=2)

    entries.append(entry)

# ================= RESULT =================

result_frame = tk.Frame(
    root,
    bg="#102D35",
    padx=10,
    pady=5
)

result_label = tk.Label(
    result_frame,
    text="",
    font=("Arial", 10, "bold"),
    bg="#102D35",
    fg=SUCCESS,
    justify="center"
)

result_label.pack()

# ================= ENTER NAME =================

def enter_name():

    if not name_entry.get().strip():

        messagebox.showwarning(
            "Warning",
            "Please enter student name."
        )

        name_entry.focus_set()
        return

    enter_btn.pack_forget()
    calculate_btn.pack(pady=5)

    entries[0].focus_set()

# ================= CALCULATE =================

def calculate(event=None):

    name = name_entry.get().strip()

    if not name:

        messagebox.showwarning(
            "Warning",
            "Enter student name."
        )
        return

    try:

        marks = [int(entry.get()) for entry in entries]

        for mark in marks:

            if mark < 0 or mark > 100:

                messagebox.showerror(
                    "Invalid Marks",
                    "Enter marks between 0 and 100."
                )
                return

    except ValueError:

        messagebox.showerror(
            "Invalid Input",
            "Enter marks in all five subjects."
        )
        return

    total = sum(marks)
    average = total / 5
    percentage = (total / 500) * 100

    failed_subjects = [
        i + 1 for i, mark in enumerate(marks)
        if mark < 25
    ]

    if failed_subjects:

        grade = "FAIL"
        color = ERROR

        failed_text = (
            "Failed Subject(s): "
            + ", ".join(str(i) for i in failed_subjects)
        )

    else:

        failed_text = ""

        if percentage >= 90:
            grade = "A Grade"

        elif percentage >= 75:
            grade = "B Grade"

        elif percentage >= 60:
            grade = "C Grade"

        else:
            grade = "PASS"

        color = SUCCESS

    result_label.config(
        text=(
            f"Student: {name}\n"
            f"Total: {total}/500\n"
            f"Average: {average:.2f}\n"
            f"Percentage: {percentage:.2f}%\n"
            f"Grade: {grade}\n"
            f"{failed_text}"
        ),
        fg=color
    )

    result_frame.pack(pady=5)

    calculate_btn.pack_forget()
    new_student_btn.pack(pady=5)

# ================= NEW STUDENT =================

def new_student():

    name_entry.delete(0, tk.END)

    for entry in entries:
        entry.delete(0, tk.END)

    result_label.config(text="")

    result_frame.pack_forget()
    new_student_btn.pack_forget()
    calculate_btn.pack_forget()

    enter_btn.pack(pady=5)

    name_entry.focus_set()

# ================= FOCUS NEXT =================

def focus_next(event, next_entry):

    next_entry.focus_set()
    return "break"

# ================= BUTTONS =================

enter_btn = tk.Button(
    root,
    text="ENTER →",
    font=("Arial", 11, "bold"),
    bg=BUTTON_BLUE,
    fg="white",
    width=20,
    relief="flat",
    cursor="hand2",
    command=enter_name
)

calculate_btn = tk.Button(
    root,
    text="CALCULATE RESULT",
    font=("Arial", 11, "bold"),
    bg=BUTTON_GREEN,
    fg="white",
    width=20,
    relief="flat",
    cursor="hand2",
    command=calculate
)

new_student_btn = tk.Button(
    root,
    text="NEW STUDENT ↻",
    font=("Arial", 11, "bold"),
    bg=BUTTON_BLUE,
    fg="white",
    width=20,
    relief="flat",
    cursor="hand2",
    command=new_student
)

# ================= KEYBOARD NAVIGATION =================

name_entry.bind(
    "<Return>",
    lambda event: (enter_name(), "break")
)

for i in range(4):

    entries[i].bind(
        "<Return>",
        lambda event, next_entry=entries[i + 1]:
        focus_next(event, next_entry)
    )

entries[4].bind("<Return>", calculate)

# ================= START =================

enter_btn.pack(pady=5)

name_entry.focus_set()

root.mainloop()