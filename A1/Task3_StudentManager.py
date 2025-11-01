from tkinter import *
from tkinter import ttk

# Load student data
def load_data():
    students = []
    try:
        with open("A1\\studentMarks.txt", "r") as f:
            lines = f.read().splitlines()
            for line in lines[1:]:
                parts = line.split(",")
                student = {
                    "id": parts[0],
                    "name": parts[1],
                    "marks": list(map(int, parts[2:5])),
                    "exam": int(parts[5])
                }
                student["coursework_total"] = sum(student["marks"])
                student["overall_percentage"] = (student["coursework_total"] + student["exam"]) / 160 * 100
                if student["overall_percentage"] >= 70:
                    student["grade"] = "A"
                elif student["overall_percentage"] >= 60:
                    student["grade"] = "B"
                elif student["overall_percentage"] >= 50:
                    student["grade"] = "C"
                elif student["overall_percentage"] >= 40:
                    student["grade"] = "D"
                else:
                    student["grade"] = "F"
                students.append(student)
        return students
    except Exception as e:
        output_field.delete(1.0, END)
        output_field.insert(END, f"Error loading data: {e}")
        return []

# Format student info
def format_student(student):
    return (f"Student Name: {student['name']}\n"
            f"Student Number: {student['id']}\n"
            f"Total Coursework: {student['coursework_total']}\n"
            f"Exam Mark: {student['exam']}\n"
            f"Overall Percentage: {student['overall_percentage']:.2f}%\n"
            f"Grade: {student['grade']}")

# Display all students
def view_all():
    text = ""
    for s in students:
        text += format_student(s) + "\n" + "-"*40 + "\n"
    avg = sum(s["overall_percentage"] for s in students)/len(students)
    text += f"\nNumber of students: {len(students)}\nAverage percentage: {avg:.2f}%"
    output_field.delete(1.0, END)
    output_field.insert(END, text)

# Display selected student
def view_selected():
    name = student_dropdown.get()
    for s in students:
        if s["name"] == name:
            output_field.delete(1.0, END)
            output_field.insert(END, format_student(s))
            break

# Highest overall
def show_highest():
    top = max(students, key=lambda x: x["overall_percentage"])
    output_field.delete(1.0, END)
    output_field.insert(END, format_student(top))

# Lowest overall
def show_lowest():
    low = min(students, key=lambda x: x["overall_percentage"])
    output_field.delete(1.0, END)
    output_field.insert(END, format_student(low))

# GUI
window = Tk()
window.title("Student Manager")
window.geometry("650x600")

Label(window, text="Student Manager", font=("Arial", 16)).pack(pady=10)

# Buttons frame
btn_frame = Frame(window)
btn_frame.pack(pady=5)
btn1 = Button(btn_frame, text="View All Student Records", width=20, command=view_all)
btn2 = Button(btn_frame, text="Show Highest Score", width=20, command=show_highest)
btn3 = Button(btn_frame, text="Show Lowest Score", width=20, command=show_lowest)
btn1.grid(row=0, column=0, padx=5)
btn2.grid(row=0, column=1, padx=5)
btn3.grid(row=0, column=2, padx=5)

# Dropdown and View Record button
selection_frame = Frame(window)
selection_frame.pack(pady=10)
Label(selection_frame, text="View Individual Student Record:").grid(row=0, column=0, padx=5)
student_dropdown = ttk.Combobox(selection_frame, width=30, state="readonly")
student_dropdown.grid(row=0, column=1, padx=5)
view_button = Button(selection_frame, text="View Record", command=view_selected)
view_button.grid(row=0, column=2, padx=5)

# Output text field frame (same width as buttons frame)
output_frame = Frame(window)
output_frame.pack(pady=10)
output_field = Text(output_frame, width=66, height=25)
output_field.pack()

# Load data
students = load_data()
student_dropdown['values'] = [s["name"] for s in students]

window.mainloop()