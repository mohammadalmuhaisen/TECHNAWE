import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import base64
import io
import webbrowser
from PIL import Image, ImageTk
from images_data import IMAGES_B64




window = tk.Tk()
window.title("TECHNAWE")
window.geometry("800x600")

# ===== Beige & Brown theme colors =====
BG = "#F5EBDD"
ENTRY_BG = "#FFFAF2"
DISABLED_BG = "#E8DCC8"
DISABLED_FG = "#9C8A74"
BTN_BG = "#8B5E3C"
BTN_ACTIVE = "#6B4423"
BTN_FG = "#FFF8EE"
TEXT = "#4A2F1B"
ENTRY_FG = "#3E2A1C"
RESULT = "#7A5230"
CLEAR = "#A0402A"
BORDER = "#C9B08F"

window.configure(bg=BG)

style = ttk.Style()
style.theme_use("clam")
style.configure("TCombobox",
                fieldbackground=ENTRY_BG,
                background=BTN_BG,
                foreground=ENTRY_FG,
                arrowcolor=BTN_FG,
                bordercolor=BORDER,
                lightcolor=ENTRY_BG,
                darkcolor=BORDER)
style.map("TCombobox",
          fieldbackground=[("readonly", ENTRY_BG)],
          foreground=[("readonly", ENTRY_FG)],
          selectbackground=[("readonly", ENTRY_BG)],
          selectforeground=[("readonly", ENTRY_FG)],
          background=[("active", BTN_ACTIVE)])
window.option_add("*TCombobox*Listbox.background", ENTRY_BG)
window.option_add("*TCombobox*Listbox.foreground", ENTRY_FG)
window.option_add("*TCombobox*Listbox.selectBackground", BTN_BG)
window.option_add("*TCombobox*Listbox.selectForeground", BTN_FG)

BTN_STYLE = {"bg": BTN_BG, "fg": BTN_FG, "activebackground": BTN_ACTIVE,
             "activeforeground": BTN_FG, "disabledforeground": DISABLED_FG}
ENTRY_STYLE = {"bg": ENTRY_BG, "fg": ENTRY_FG, "insertbackground": ENTRY_FG,
               "disabledbackground": DISABLED_BG, "disabledforeground": DISABLED_FG,
               "highlightthickness": 1, "highlightbackground": BORDER,
               "highlightcolor": BTN_BG, "relief": "flat"}
# ======================================

main_frame = tk.Frame(window, bg=BG)
gpa_frame = tk.Frame(window, bg=BG)
labs_frame = tk.Frame(window, bg=BG)

has_gpa_var = tk.IntVar()

grades_boxes = []
hours_boxes = []

grade_points = {
    "A+": 4.2,
    "A": 4.0,
    "A-": 3.75,
    "B+": 3.5,
    "B": 3.25,
    "B-": 3.0,
    "C+": 2.75,
    "C": 2.5,
    "C-": 2.25,
    "D+": 2.0,
    "D": 1.75,
    "D-": 1.5
                   }



labs_info = {
    "NB66": {
        "building": "Classroom Complex",
        "floor": "Ground Floor",
        "direction": "Middle",
        "image": "NB66 NB63 2.png",
        "video": "https://youtu.be/y2t5aCGq2Kw"
    },
    "NB63": {
        "building": "Classroom Complex",
        "floor": "Ground Floor",
        "direction": "Middle",
        "image": "NB66 NB63 2.png",
        "video": "https://youtu.be/y2t5aCGq2Kw"
    },
    "SA1": {
        "building": "Dean's Office for Student Affairs",
        "floor": "Ground Floor",
        "direction": "Middle",
        "image": "SA1.png",
        "video": "https://youtu.be/IMxeXozxAhU"
    },
    "CIS01": {
        "building": "PH3",
        "floor": "L1",
        "direction": "Medical buildings",
        "image": "PH3 2.png",
        "video": "https://youtu.be/nZlw0tkDmq8"
    },
    "CIS02": {
        "building": "PH3",
        "floor": "L1",
        "direction": "Medical buildings",
        "image": "PH3 2.png",
        "video": "https://youtu.be/nZlw0tkDmq8"
    },
    "CIS03": {
        "building": "PH1",
        "floor": "L1",
        "direction": "Medical buildings",
        "image": "PH1 2.png",
        "video": "https://youtu.be/vtk5eI37AlA"
    },
    "CIS04": {
        "building": "G2",
        "floor": "L2",
        "direction": "Engineering buildings",
        "image": "G2.png",
        "video": "https://www.youtube.com/watch?v=hSV4Z2YyFm8"
    },
    "CIS05": {
        "building": "G2",
        "floor": "L2",
        "direction": "Engineering buildings",
        "image": "G2.png",
        "video": "https://www.youtube.com/watch?v=hSV4Z2YyFm8"
    },
    "CIS06": {
        "building": "N2",
        "floor": "L1",
        "direction": "Engineering buildings",
        "image": "N2-ENG.png",
        "video": "https://youtu.be/3TkYvrsWypY"
    },
    "CS01": {
        "building": "PH3",
        "floor": "L1",
        "direction": "Medical buildings",
        "image": "PH3 2.png",
        "video": "https://youtu.be/nZlw0tkDmq8"
    },
    "CS02": {
        "building": "PH1",
        "floor": "L1",
        "direction": "Medical buildings",
        "image": "PH1 2.png",
        "video": "https://youtu.be/vtk5eI37AlA"
    },
    "CS03": {
        "building": "PH1",
        "floor": "L1",
        "direction": "Medical buildings",
        "image": "PH1 2.png",
        "video": "https://youtu.be/vtk5eI37AlA"
    },
    "CS06": {
        "building": "C5",
        "floor": "L1",
        "direction": "Engineering buildings",
        "image": "C5.png",
        "video": "https://youtu.be/YlrZYyz1hLM"
    },
    "SE01": {
        "building": "N1",
        "floor": "L0",
        "direction": "Engineering buildings",
        "image": "N1-ENG.png",
        "video": "https://youtu.be/3pDNhP7AuuA"
    },
    "SE02": {
        "building": "N1",
        "floor": "L0",
        "direction": "Engineering buildings",
        "image": "N1-ENG.png",
        "video": "https://youtu.be/3pDNhP7AuuA"
    },
    "SE03": {
        "building": "N1",
        "floor": "L0",
        "direction": "Engineering buildings",
        "image": "N1-ENG.png",
        "video": "https://youtu.be/3pDNhP7AuuA"
    },
    "SE04": {
        "building": "C1",
        "floor": "L2",
        "direction": "Engineering buildings",
        "image": "C1.png",
        "video": "https://youtu.be/YlrZYyz1hLM"
    },
    "CPE06": {
        "building": "M7",
        "floor": "L2",
        "direction": "Engineering buildings",
        "image": "M7.png",
        "video": "https://youtu.be/WxM-7fU2UkI"
    },
    "CPE09": {
        "building": "E4",
        "floor": "L2",
        "direction": "Engineering buildings",
        "image": "E4.png",
        "video": "https://youtu.be/fsVYhGzbHhE"
    },
    "CAD1": {
        "building": "M6",
        "floor": "L2",
        "direction": "Engineering buildings",
        "image": "M6.png",
        "video": "https://youtu.be/YttZpijam4I"
    },
    "CAD2": {
        "building": "M5",
        "floor": "L2",
        "direction": "Engineering buildings",
        "image": "M5.png",
        "video": "https://youtu.be/YttZpijam4I"
    },
    "GIS": {
        "building": "C5",
        "floor": "L2",
        "direction": "Engineering buildings",
        "image": "C5.png",
        "video": "https://youtu.be/YlrZYyz1hLM"
    },
    "NES02": {
        "building": "E1",
        "floor": "L3",
        "direction": "Engineering buildings",
        "image": "E1.png",
        "video": "https://youtu.be/HJCuFhI4SY4"
    },
    "N2": {
        "building": "N2",
        "floor": "L1",
        "direction": "Medical buildings",
        "image": "N2-MED 2.png",
        "video": "https://youtu.be/72KrSUzJhQg"
    },
    "M4": {
        "building": "M4",
        "floor": "L3",
        "direction": "Medical buildings",
        "image": "M4-MED.png",
        "video": "https://youtu.be/NioZ_YGupMA"
    }
}



def show_gpa_page():
    main_frame.pack_forget()
    gpa_frame.pack(fill="both", expand=True)

def show_main_page():
    gpa_frame.pack_forget()
    labs_frame.pack_forget()
    main_frame.pack(fill="both", expand=True)

def show_labs_page():
    main_frame.pack_forget()
    labs_frame.pack(fill="both", expand=True)

def toggle_gpa_fields():
    if has_gpa_var.get() == 1:
        privious_gpa.config(state = "normal")
        privious_hours.config(state = "normal")
    else:
        privious_gpa.config(state = "disabled")
        privious_hours.config(state = "disabled")

def open_lab_video():
    selected_lab = lab_combobox.get()
    if selected_lab in labs_info:
        video_url = labs_info[selected_lab].get("video", "")
        if video_url:
            webbrowser.open(video_url)
        else:
            messagebox.showinfo("No Video", "No video is available for this lab yet.", parent=labs_frame)

def display_lab_info(event=None):
    selected_lab = lab_combobox.get()

    if selected_lab in labs_info:
        info = labs_info[selected_lab]

        details_text = f"Building: {info['building']}\nFloor: {info['floor']}\nDirection: {info['direction']}"
        lab_details_label.config(text=details_text)

        image_key = info['image']

        try:
            b64_data = IMAGES_B64[image_key]
            img_bytes = base64.b64decode(b64_data)
            pil_image = Image.open(io.BytesIO(img_bytes))
            pil_image.thumbnail((800, 600))

            img = ImageTk.PhotoImage(pil_image)

            lab_image_label.config(image=img)
            lab_image_label.image = img

        except Exception as e:
            lab_image_label.config(image="")
            messagebox.showerror("Error", f"Could not open image:\n{e}", parent=labs_frame)

        if info.get("video", ""):
            video_button.config(state="normal")
        else:
            video_button.config(state="disabled")

def subject_data():
    try:
        sn = int(nof.get())
    except ValueError:
        messagebox.showwarning("Error", "Please enter a valid number!",parent=gpa_frame)
        return

    grades_boxes.clear()
    hours_boxes.clear()

    for W in subjects_frame.winfo_children():
        W.destroy()

    tk.Label(subjects_frame, text="Grade", font=("Arial", 12, "bold"), bg=BG, fg=TEXT).grid(row=0, column=0, pady=5)
    tk.Label(subjects_frame, text="Credit Hour", font=("Arial", 12, "bold"), bg=BG, fg=TEXT).grid(row=0, column=1, pady=5)

    for i in range(sn):
        grades_menu = ttk.Combobox(subjects_frame, values=["A+","A","A-","B+","B","B-","C+","C","C-","D+","D","D-"], font=("Arial", 11), width=10)
        hours_menu = ttk.Combobox(subjects_frame, values=["3","2","1"], font=("Arial", 11), width=8)

        grades_menu.grid(row=i+1, column=0, pady=2, padx=5)
        hours_menu.grid(row=i+1, column=1, pady=2, padx=5)

        grades_boxes.append(grades_menu)
        hours_boxes.append(hours_menu)




def CG():
    total_hours = 0
    total_points = 0.0
    for j in range(len(grades_boxes)):
        g = grades_boxes[j].get()

        try:
            h = int(hours_boxes[j].get())
            point = grade_points[g]
        except ValueError:
            messagebox.showwarning("Error", "Please select credit hours for all subjects!", parent=gpa_frame)
            return
        except KeyError:
            messagebox.showwarning("Error", "Please select a grade for all subjects!", parent=gpa_frame)
            return

        total_hours += h
        total_points += (point * h)

    if total_hours == 0:
        messagebox.showwarning("Error", "Please enter a valid number!",parent=gpa_frame)
        return

    semester_gpa = total_points / total_hours
    messagesg.config(text=f"- Semester GPA : ( {semester_gpa:.2f} )  ^_^")

    if has_gpa_var.get() == 1:
        try:
            p_gpa = float(privious_gpa.get())
            p_hours = int(privious_hours.get())
        except ValueError:
            messagebox.showwarning("Error", "Please enter valid numbers for Previous GPA and Hours!", parent=gpa_frame)
            return

        p_points = p_gpa * p_hours
        cumulative_points = p_points + total_points
        cumulative_hours = p_hours + total_hours
        cumulative_gpa = cumulative_points / cumulative_hours
        messagecg.config(text=f"- Cumulative GPA : ( {cumulative_gpa:.2f} ) :)")



def clear_data():
    has_gpa_var.set(0)

    privious_gpa.config(state="normal")
    privious_gpa.delete(0, tk.END)
    privious_gpa.config(state="disabled")

    privious_hours.config(state="normal")
    privious_hours.delete(0, tk.END)
    privious_hours.config(state="disabled")

    nof.delete(0, tk.END)

    grades_boxes.clear()
    hours_boxes.clear()
    for widget in subjects_frame.winfo_children():
        widget.destroy()

    messagesg.config(text="")
    messagecg.config(text="")




backbutton = tk.Button(gpa_frame, text="< Back to Main Menu", command=show_main_page, **BTN_STYLE)
backbutton.pack(pady=5, anchor="nw", padx=10)


gpa_chekbox = tk.Checkbutton(gpa_frame,text = "I have a Cumulative GPA",variable = has_gpa_var,command=toggle_gpa_fields,
                             bg=BG, fg=TEXT, activebackground=BG, activeforeground=TEXT, selectcolor=ENTRY_BG)
gpa_chekbox.place(x=90,y=100)

messagegpa = tk.Label(gpa_frame,text = "Your Privious GPA: ", font=("Arial", 13), bg=BG, fg=TEXT)
messagegpa.place(x=89,y=140)

privious_gpa = tk.Entry(gpa_frame,state = "disabled",font=("Arial", 12), width=15, **ENTRY_STYLE)
privious_gpa.place(x=95,y=166)

messageph = tk.Label(gpa_frame,text = "Credit hours: ", font=("Arial", 13), bg=BG, fg=TEXT)
messageph.place(x=95,y=205)

privious_hours = tk.Entry(gpa_frame,state = "disabled",font=("Arial", 12), width=15, **ENTRY_STYLE)
privious_hours.place(x=95,y=230)

messagenos = tk.Label(gpa_frame,text = "Number of Subjects:", font=("Arial", 13), bg=BG, fg=TEXT)
messagenos.place(x=300,y=140)

nof = tk.Entry(gpa_frame,state = "normal", font=("Arial", 12), width=15, **ENTRY_STYLE)
nof.place(x=300,y=166)

subjects_frame = tk.Frame(gpa_frame, bg=BG)
subjects_frame.place(x=250,y=205)

buttonSu = tk.Button(gpa_frame,text = "Enter",command = subject_data,font=("Arial", 12), width=10, **BTN_STYLE )
buttonSu.place(x=525,y=166)#enter

buttonCG = tk.Button(gpa_frame,text = "Calculate GPA",command = CG ,font=("Arial", 12), width=15, **BTN_STYLE)
buttonCG.place(x=525,y=225)

buttonClear = tk.Button(gpa_frame, text="Clear Data", command=clear_data, fg=CLEAR, bg=BG,
                        activebackground=DISABLED_BG, activeforeground=CLEAR,
                        highlightbackground=CLEAR, font=("Arial", 12), width=15)
buttonClear.place(x=525,y=275)

messagesg = tk.Label(gpa_frame, text="", font=("Arial", 13, "bold"), bg=BG, fg=RESULT)
messagesg.place(x=520, y=360)

messagecg = tk.Label(gpa_frame, text="", font=("Arial", 13, "bold"), bg=BG, fg=RESULT)
messagecg.place(x=520, y=400)



labs_back_btn = tk.Button(labs_frame, text="< Back to Main Menu", command=show_main_page, **BTN_STYLE)
labs_back_btn.pack(pady=5, anchor="nw", padx=10)

tk.Label(labs_frame, text="Select a Lab:", font=("Arial", 12), bg=BG, fg=TEXT).pack(pady=10)

lab_combobox = ttk.Combobox(labs_frame, values=list(labs_info.keys()), state="readonly")
lab_combobox.pack(pady=5)
lab_combobox.bind("<<ComboboxSelected>>", display_lab_info)

lab_details_label = tk.Label(labs_frame, text="", font=("Arial", 14), justify="left", bg=BG, fg=TEXT)
lab_details_label.pack(pady=20)


lab_image_label = tk.Label(labs_frame, bg=BG)
lab_image_label.pack(pady=10)

video_button = tk.Button(labs_frame, text="How to Get There (Video)", command=open_lab_video, state="disabled", **BTN_STYLE)
video_button.pack(pady=5)


message = tk.Label(main_frame,text = "Welcome ya TECHNAWE!", font=("Arial", 22, "bold"), bg=BG, fg=TEXT)
message.pack(pady = 30)

button_1 = tk.Button(main_frame,text = "GPA Calculater",command = show_gpa_page, font=("Arial", 16), width=20, height=2, **BTN_STYLE)
button_1.pack(pady = 20)

button_2 = tk.Button(main_frame,text = "Lab Locations",command = show_labs_page, font=("Arial", 16), width=20, height=2, **BTN_STYLE)
button_2.pack(pady = 20)

main_frame.pack(fill="both", expand=True)
window.mainloop()
