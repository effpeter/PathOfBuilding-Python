import tkinter as tk
from tkinter import ttk

build_name = "Unnamed build"

root = tk.Tk()
root.title("Path of Building")

main_frame = ttk.Frame(root, padding="3 3 12 12", height=500, width=800)
main_frame.pack(fill=tk.BOTH, expand=True)

# Top panel containing Save buttons, and build selectors
top_frame = tk.Frame(main_frame, bg="darkgrey", height=20, width=700)
top_frame.pack(fill=tk.X, side=tk.TOP)

back_button = tk.Button(master=top_frame, text="<< Back", bg="black", fg="white")
back_button.pack(side=tk.LEFT)
text1 = tk.Label(master=top_frame, text="Current build: ", bg="darkgrey", fg="white")
text1.pack(side=tk.LEFT)
buildname_text = tk.Label(master=top_frame, text = build_name, bg="black", fg="white")
buildname_text.pack(side=tk.LEFT)
save_button = tk.Button(master=top_frame, text="Save", bg="black", fg="white")
save_button.pack(side=tk.LEFT)
save_as_button = tk.Button(master=top_frame, text="Save As", bg="black", fg="white")
save_as_button.pack(side=tk.LEFT)

# Bottom frame containing everything else
bottom_frame = tk.Frame(main_frame, bg="white", height=200, width=700)
bottom_frame.pack(side=tk.BOTTOM, fill=tk.BOTH, expand=True)

# Bottom left frame containing selector buttons, characgter stats, and about panel
bottom_left_frame = tk.Frame(bottom_frame, bg="gray", width=200)
bottom_left_frame.pack(side=tk.LEFT, fill=tk.Y, padx=5, pady=5)

# About frame containing Update check, Options, About, and version
about_frame = tk.Frame(bottom_left_frame, bg="red", height=50, width=200)
about_frame.pack(side=tk.BOTTOM)

about_buttons = tk.Frame(master=about_frame)
about_buttons.pack(side=tk.LEFT)
version_text = tk.Label(master=about_frame, text="PoB Community Fork\nVersion: asdf")
version_text.pack(side=tk.RIGHT)

update_button = tk.Button(master=about_buttons, text="Check for Update")
update_button.pack()
options_button = tk.Button(master=about_buttons, text="Options")
options_button.pack(side=tk.LEFT)
about_button = tk.Button(master=about_buttons, text="About")
about_button.pack(side=tk.LEFT)

# the main frame containing tree, and other options
bottom_right_frame = tk.Frame(bottom_frame, bg="blue", width=500)
bottom_right_frame.pack(expand=True, fill=tk.BOTH, pady=5, padx=5)

root.update_idletasks()
width = root.winfo_width()
height = root.winfo_height()
# root._window.geometry(f"{width}x{height}")
root.geometry(f"{width}x{height}")
root.mainloop()
