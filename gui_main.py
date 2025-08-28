


from pathlib import Path
from tkinter import *
from tkinter import messagebox,filedialog
import subprocess
import sys
import os
import shutil
import json


PATHS_FILE = "filepaths.json"
FORMATS_FILE = "file_formats.json"

selected_files=[]

def load_path_data():
    if os.path.exists(PATHS_FILE):
        with open(PATHS_FILE,'r') as file:
            paths = json.load(file)
        return {category: Path(path) for category, path in paths.items()}

def load_format_data():
    if os.path.exists(FORMATS_FILE):
        with open(FORMATS_FILE,'r') as file:
            return json.load(file)

def organize_process(files):
    file_formats = load_format_data()
    file_paths = load_path_data()

    # Ensure directories exist
    for category, path in file_paths.items():
        if not path.exists():
            path.mkdir(parents=True, exist_ok=True)

    for file in files:
        file_path = Path(file)  # Convert to Path object
        file_extension = file_path.suffix.lower()
        moved = False

        for category, extensions in file_formats.items():
            if file_extension in extensions:
                shutil.move(str(file_path), str(file_paths[category]))  # Convert Path to string for shutil
                moved = True
                break

        if not moved:
            shutil.move(str(file_path), str(file_paths["Others"]))  # Default move

# Fetch files function
def fetch_files():
    global selected_files
    files = filedialog.askopenfilenames(title="Select Files To Organize")
    if files:
        selected_files.extend(files)
        messagebox.showinfo("Files Selected", f"You have selected {len(selected_files)} file(s)")
        print(selected_files)
    else:
        messagebox.showerror("No Files Selected", "You have not selected any files")

def organize_files():
    global selected_files
    if not selected_files:
        messagebox.showerror("File Error", "You have not put any file(s)")
        return
    try:
        organize_process(selected_files)
        messagebox.showinfo("Success", "Files organized successfully!")
        selected_files.clear()
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {e}")


#sort folders function
def folder_sort():
    path = entry_1.get().strip()
    if not os.path.exists(path):
        messagebox.showerror("Error", "The specified path does not exist.")
        return
    try:
        files = os.listdir(path)
        moved_files = 0

        for file in files:
            if file.endswith('.ini'):
                continue
            name, extension = os.path.splitext(file)
            extension = extension[1:]  # Remove the dot from the extension
            if extension == "":
                continue
            if not os.path.exists(path + '/' + extension):
                os.makedirs(path + "/" + extension)

            shutil.move(path + '/' + file, path + '/' + extension + '/' + file)
            moved_files += 1
        messagebox.showinfo("Success", f"Folder Sorted Out! {moved_files} files were moved.")
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {e}")

##GUI RELATED##
#HANDLES ASSETS
OUTPUT_PATH = Path(__file__).parent
ASSETS_PATH = OUTPUT_PATH / Path(r"assets\frame0")
def relative_to_assets(path: str) -> Path:
    return ASSETS_PATH / Path(path)

def access_ext(prog):
    subprocess.Popen([sys.executable,prog])

#CONFIG WINDOW
window = Tk()

window.geometry("960x540")
window.configure(bg = "#FFFFFF")
window.title("Automated File Manager")

logo = PhotoImage(file=relative_to_assets("logo.png"))
window.iconphoto(False,logo)
window.resizable(False, False)

#CONFIG CANVAS
canvas = Canvas(
    window,
    bg = "#FFFFFF",
    height = 540,
    width = 960,
    bd = 0,
    highlightthickness = 0,
    relief = "ridge"
)

##DESIGN##
#BACKGROUND
canvas.place(x = 0, y = 0)
image_image_1 = PhotoImage(
    file=relative_to_assets("image_1.png"))
image_1 = canvas.create_image(
    480.0,
    270.0,
    image=image_image_1
)

#SEAS
image_image_2 = PhotoImage(
    file=relative_to_assets("image_2.png"))
image_2 = canvas.create_image(
    585.0,
    381.0,
    image=image_image_2
)

#DOGE
image_image_3 = PhotoImage(
    file=relative_to_assets("image_3.png"))
image_3 = canvas.create_image(
    105.0,
    270.0,
    image=image_image_3
)

#TITLE
image_image_4 = PhotoImage(
    file=relative_to_assets("image_4.png"))
image_4 = canvas.create_image(
    570.0,
    100.0,
    image=image_image_4
)

#SORT FOLDER TEXT
canvas.create_text(
    455,
    374.0,
    anchor="nw",
    text="Sort Folder By File Type",
    fill="#FFFFFF",
    font=("Arial Italic", 20 * -1)
)

#ORGANIZE SELECTED FILES TEXT
canvas.create_text(
    355.0,
    204.0,
    anchor="nw",
    text="Organize Selected Files Into Designated Folders",
    fill="#FFFFFF",
    font=("Arial Italic", 20 * -1)
)

#MANAGE FILE EXTENSIONS
button_image_1 = PhotoImage(
    file=relative_to_assets("button_1.png"))
button_1 = Button(
    image=button_image_1,
    borderwidth=0,
    highlightthickness=0,
    command=lambda:access_ext('gui_extensions.py'),
    relief="flat"
)
button_1.place(
    x=36.0,
    y=366.0,
    width=138.0,
    height=36.0
)

#MANAGE FILE PATHS
button_image_2 = PhotoImage(
    file=relative_to_assets("button_2.png"))
button_2 = Button(
    image=button_image_2,
    borderwidth=0,
    highlightthickness=0,
    command=lambda: access_ext('gui_paths.py'),
    relief="flat"
)
button_2.place(
    x=36.0,
    y=419.0,
    width=138.0,
    height=36.0
)

#EXIT
button_image_3 = PhotoImage(
    file=relative_to_assets("button_3.png"))
button_3 = Button(
    image=button_image_3,
    borderwidth=0,
    highlightthickness=0,
    command=lambda: quit(),
    relief="flat"
)
button_3.place(
    x=36.0,
    y=472.0,
    width=138.0,
    height=36.0
)

#SELECT FILES
button_image_4 = PhotoImage(
    file=relative_to_assets("button_4.png"))
button_4 = Button(
    image=button_image_4,
    borderwidth=0,
    highlightthickness=0,
    command=fetch_files,
    relief="flat"
)
button_4.place(
    x=232.0,
    y=240.0,
    width=329.0,
    height=95.0
)

#ORGANIZE FILES
button_image_5 = PhotoImage(
    file=relative_to_assets("button_5.png"))
button_5 = Button(
    image=button_image_5,
    borderwidth=0,
    highlightthickness=0,
    command=organize_files,
    relief="flat"
)
button_5.place(
    x=581.0,
    y=240.0,
    width=329.0,
    height=95.0
)

#SORT FOLDER
button_image_6 = PhotoImage(
    file=relative_to_assets("button_6.png"))
button_6 = Button(
    image=button_image_6,
    borderwidth=0,
    highlightthickness=0,
    command=folder_sort,
    relief="flat"
)
button_6.place(
    x=445.0,
    y=445.0,
    width=251.0,
    height=63.0
)

#FOLDER PATH ENTRY
entry_image_1 = PhotoImage(
    file=relative_to_assets("entry_1.png"))
entry_bg_1 = canvas.create_image(
    580.5,
    421.0,
    image=entry_image_1

)
entry_1 = Entry(
    bd=0,
    bg="#D9D9D9",
    fg="#000716",
    highlightthickness=0,
    
)
entry_1.insert(0,"Enter Folder Path to Continue")

entry_1.place(
    x=274.0,
    y=405.0,
    width=613.0,
    height=30.0
)

window.mainloop()