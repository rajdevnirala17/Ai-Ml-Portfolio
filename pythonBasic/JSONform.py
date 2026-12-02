import tkinter as tk
import json
import os
from tkinter import messagebox

root = tk.Tk()
FILE_NAME ="Student.json"
root.title("Student Registration")
root.geometry("1000x800")
root.configure(bg="#04fb29")
root.resizable(False,False)

label0 = tk.Label(root,text ="Student Registration",font =("arial",40,"bold"),fg="Black",bg="lightblue")
label0.pack(pady=20)

label = tk.Label(root,text ="ID",font =("arial",20,"bold"),fg="Black",bg="lightblue")
label.pack(pady=20)
entry1_id= tk.Entry(root)
entry1_id.pack()

label1 = tk.Label(root,text ="Name",font =("arial",20,"bold"),fg="Black",bg="lightblue")
label1.pack(pady=20)
entry2_name = tk.Entry(root)
entry2_name.pack()

label2 = tk.Label(root,text ="course",font =("arial",20,"bold"),fg="Black",bg="lightblue")
label2.pack(pady=20)
entry3_course = tk.Entry(root)
entry3_course.pack()

label3 = tk.Label(root,text ="Age",font =("arial",20,"bold"),fg="Black",bg="lightblue")
label3.pack(pady=20)
entry4_age = tk.Entry(root)
entry4_age.pack()


def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME,"r") as file:
            return json.load(file)

    return []

def save_data(data):
    with open(FILE_NAME,"w") as file:
        json.dump(data,file,indent =4)

def register_students():

    name=entry2_name.get()
    age=entry4_age.get()
    course=entry3_course.get()
    students=load_data()
    if len(students) == 0:
        student_id=1
    else:
        student_id = students[-1]["id"]+1
    student ={
        "id":student_id,
        "name": name,
        "age":int(age),
        "course":course
    }
    students.append(student)
    save_data(students)

def update_students():
    students=load_data()
    student_id = entry1_id.get()
    student_name =entry2_name.get()
    student_course = entry3_course.get()
    student_age= entry4_age.get()


    if Student["id"]==int(student_id):
        Student["name"]=student_name
        Student["course"]=student_course
        Student["age"]=int(student_age)

    save_data(students)

button = tk.Button(root,text="Register",command=register_students)
button.pack(pady=20)

button1 = tk.Button(root,text="update",command=update_students)
button1.pack()

root.mainloop()

