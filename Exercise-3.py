import tkinter as tk
from tkinter import messagebox, simpledialog

root = tk.Tk()
root.title("Student Marks Viewer")
root.geometry("350x500")   #This section creates my main window
root.config(bg="lightblue")

students = []
with open("Advanced Prog Exercises//studentMarks.txt", "r") as file:
    count = int(file.readline().strip())
    for line in file:
        parts = line.strip().split(",")
        number = parts[0]
        name = parts[1]
        c1, c2, c3 = map(int, parts[2:5])
        exam = int(parts[5])

        coursework_total = c1 + c2 + c3
        total = coursework_total + exam
        percent = (total / 160) * 100

        if percent >= 70:
            grade = "A"
        elif percent >= 60:
            grade = "B"
        elif percent >= 50:
            grade = "C"
        elif percent >= 40:
            grade = "D"
        else:
            grade = "F"

        students.append({
            "num": number,
            "name": name,
            "coursework": coursework_total,
            "exam": exam,
            "total": total,
            "percent": percent,
            "grade": grade
        })

# Functions
def show_all_students():
    output_box.delete(1.0, tk.END)
    total_percent = 0

    for s in students:
        output_box.insert(tk.END, f"{s['name']} ({s['num']})\n")
        output_box.insert(tk.END, f"Coursework: {s['coursework']}/60\n")
        output_box.insert(tk.END, f"Exam: {s['exam']}/100\n")
        output_box.insert(tk.END, f"Overall %: {s['percent']:.2f}%\n")
        output_box.insert(tk.END, f"Grade: {s['grade']}\n\n")
        total_percent += s["percent"]

    average = total_percent / len(students)
    output_box.insert(tk.END, f"Total Students: {len(students)}\n")
    output_box.insert(tk.END, f"Class Average: {average:.2f}%\n")

def show_one_student():
    name = simpledialog.askstring("Search Student", "Enter student name:")
    if not name:
        return

    output_box.delete(1.0, tk.END)

    for s in students:
        if s["name"].lower() == name.lower():
            output_box.insert(tk.END, f"{s['name']} ({s['num']})\n")
            output_box.insert(tk.END, f"Coursework: {s['coursework']}/60\n")
            output_box.insert(tk.END, f"Exam: {s['exam']}/100\n")
            output_box.insert(tk.END, f"Overall %: {s['percent']:.2f}%\n")
            output_box.insert(tk.END, f"Grade: {s['grade']}")
            return

    messagebox.showerror("Error", "Student not found")

def show_highest_student():
    top = max(students, key=lambda x: x["percent"])
    output_box.delete(1.0, tk.END)
    output_box.insert(tk.END, f"Highest Score\n{top['name']} ({top['num']})\n")
    output_box.insert(tk.END, f"Percentage: {top['percent']:.2f}%\nGrade: {top['grade']}")

def show_lowest_student():
    low = min(students, key=lambda x: x["percent"])
    output_box.delete(1.0, tk.END)
    output_box.insert(tk.END, f"LOWEST SCORE\n{low['name']} ({low['num']})\n")
    output_box.insert(tk.END, f"Percentage: {low['percent']:.2f}%\nGrade: {low['grade']}")


output_box = tk.Text(root, width=60, height=20)
output_box.pack()

tk.Button(root, text="View All Students", command=show_all_students).pack(fill="x")
tk.Button(root, text="View Individual Student", command=show_one_student).pack(fill="x")
tk.Button(root, text="Show Highest Score", command=show_highest_student).pack(fill="x")
tk.Button(root, text="Show Lowest Score", command=show_lowest_student).pack(fill="x")

root.mainloop()
