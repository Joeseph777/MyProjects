import csv
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk, ImageFile
import os
from RechContact import RechContact
from Conditions import *

def AjouterContact():
    window = tk.Tk()
    window.title("Ajouter un Contact")
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    window.geometry(f"{screen_width}x{screen_height}")
    window.state('zoomed')
    bg_image = None
    bg_photo = None
    script_dir = os.path.dirname(os.path.abspath(__file__))
    jpeg_path = os.path.join(script_dir, "WheatfieldWithCrows.jpeg")
    
    try:
        if os.path.exists(jpeg_path):
            
            bg_image = Image.open(jpeg_path)
            
            bg_image = bg_image.resize((screen_width, screen_height), Image.Resampling.LANCZOS)
            
            bg_photo = ImageTk.PhotoImage(bg_image)
            
            canvas = tk.Canvas(window, width=screen_width, height=screen_height)
            canvas.pack(fill="both", expand=True)
            
            canvas.create_image(0, 0, image=bg_photo, anchor="nw")
            canvas.create_rectangle(0, 0, screen_width, screen_height, 
                                  fill="black", width=0, stipple="gray50", tags="overlay")
            
            main_frame_width = screen_width - 700
            main_frame_height = screen_height - 100
            
            container = tk.Frame(canvas, bg="#F5F5F5", relief="solid", bd=2)
            container.place(relx=0.5, rely=0.5, anchor="center", 
                          width=main_frame_width, height=main_frame_height)
            
            main_frame = container
            
        else:
            print(f"Image not found at: {jpeg_path}")
            window.configure(bg="#96B1B3")
            
            main_frame_width = screen_width - 400
            main_frame_height = screen_height - 300
            
            container = tk.Frame(window, bg="#96B1B3")
            container.place(relx=0.5, rely=0.5, anchor="center",
                          width=main_frame_width, height=main_frame_height)
            
            main_frame = container
            
    except Exception as e:
        print(f"Error loading background image: {e}")
        import traceback
        traceback.print_exc()  # This will show the full error traceback
        
        window.configure(bg="#96B1B3")
        
        main_frame_width = screen_width - 400
        main_frame_height = screen_height - 200
        
        container = tk.Frame(window, bg="#96B1B3")
        container.place(relx=0.5, rely=0.5, anchor="center",
                       width=main_frame_width, height=main_frame_height)
        
        main_frame = container
    
    
    if bg_photo is None:
        print("bg_photo is None, using fallback background")
        window.configure(bg="#FFFFFF")
        
        main_frame_width = screen_width - 400
        main_frame_height = screen_height - 200
        
        container = tk.Frame(window, bg="#FFFFFF")
        container.place(relx=0.5, rely=0.5, anchor="center",
                       width=main_frame_width, height=main_frame_height)
        
        main_frame = container
        main_frame.configure(bg="#9BBCBB")
    else:
        window.bg_photo = bg_photo
    title_font_size = min(32, int(screen_height * 0.035))
    label_font_size = min(16, int(screen_height * 0.018))
    entry_font_size = min(14, int(screen_height * 0.016))
    button_font_size = min(18, int(screen_height * 0.02))

    header_frame = tk.Frame(main_frame, bg="white")
    header_frame.pack(fill="x", pady=(10, 10), padx=10)
    
    title = tk.Label(header_frame, 
                    text="➕ Ajouter un Contact", 
                    fg='#2c3e50', 
                    bg="white", 
                    font=("Times New Roman", title_font_size, "bold"))
    title.pack(pady=10)
    
    subtitle = tk.Label(header_frame,
                       text="Remplissez les informations du contact",
                       fg='#7f8c8d',
                       bg="white",
                       font=("Arial", int(title_font_size * 0.7), "italic"))
    subtitle.pack(pady=5)
    
    form_frame = tk.Frame(main_frame, bg="", relief="solid", bd=1)
    form_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))
    
    shadow_frame = tk.Frame(form_frame, bg="#e0e0e0")
    shadow_frame.place(x=3, y=3, relwidth=1, relheight=1)
    shadow_frame.lower()
    
    content_frame = tk.Frame(form_frame, bg="white")
    content_frame.pack(fill="both", expand=True, padx=30, pady=30)
    
    name_frame = tk.Frame(content_frame, bg="white")
    name_frame.pack(fill="x", pady=10)
    
    label_name = tk.Label(name_frame, 
                         text="Nom:", 
                         font=("Arial", label_font_size, "bold"), 
                         bg="white", 
                         fg='#2c3e50',
                         width=12,
                         anchor="w")
    label_name.pack(side="left", padx=(0, 10))
    
    entry_name = tk.Entry(name_frame, 
                         width=30, 
                         font=("Arial", entry_font_size), 
                         bg='#f8f9fa', 
                         fg='#2c3e50',
                         relief="solid",
                         bd=2,
                         insertbackground='#3498db')
    entry_name.pack(side="left", fill="x", expand=True, ipady=8)
    
    email_frame = tk.Frame(content_frame, bg="white")
    email_frame.pack(fill="x", pady=15)
    
    label_email = tk.Label(email_frame, 
                          text="Email:", 
                          font=("Arial", label_font_size, "bold"), 
                          bg="white",  
                          fg='#2c3e50',
                          width=12,
                          anchor="w")
    label_email.pack(side="left", padx=(0, 10))
    
    entry_email = tk.Entry(email_frame, 
                          width=30, 
                          font=("Arial", entry_font_size), 
                          bg='#f8f9fa', 
                          fg='#2c3e50',
                          relief="solid",
                          bd=2,
                          insertbackground='#3498db')
    entry_email.pack(side="left", fill="x", expand=True, ipady=8)

    phone_frame = tk.Frame(content_frame, bg="white")
    phone_frame.pack(fill="x", pady=15)
    
    label_phone = tk.Label(phone_frame, 
                          text="Téléphone:", 
                          font=("Arial", label_font_size, "bold"), 
                          bg="white", 
                          fg='#2c3e50',
                          width=12,
                          anchor="w")
    label_phone.pack(side="left", padx=(0, 10))
    
    entry_phone = tk.Entry(phone_frame, 
                          width=30, 
                          font=("Arial", entry_font_size), 
                          bg='#f8f9fa', 
                          fg='#2c3e50',
                          relief="solid",
                          bd=2,
                          insertbackground='#3498db')
    entry_phone.pack(side="left", fill="x", expand=True, ipady=8)
    
    info_frame = tk.Frame(content_frame, bg="white")
    info_frame.pack(fill="x", pady=20)
    
    info_text_Name = """Conditions:
• Nom: 3-20 caractères (lettres, espaces, tirets)
"""
    info_text_Email= """Conditions:
• Email: doit contenir '@' et un domaine valide"""
    info_text_Phone= """Conditions:
• Téléphone: 8 chiffres"""
    
    info_text = info_text_Name + info_text_Email + info_text_Phone
    info_label = tk.Label(info_frame,
                         text=info_text,
                         font=("Arial", int(label_font_size * 0.8)),
                         bg="#f8f9fa",
                         fg='#7f8c8d',
                         justify="left",
                         relief="solid",
                         bd=1,
                         padx=10,
                         pady=5)
    info_label.pack(fill="x", pady=10)
    
    button_frame = tk.Frame(main_frame, bg="")
    button_frame.pack(fill="x", pady=(0, 30), padx=50)
    
    def submit_data():
        name = entry_name.get().strip()
        email = entry_email.get().strip()
        phone = entry_phone.get().strip()
        
        if not all([name, email, phone]):
            messagebox.showerror("Erreur", "Veuillez remplir tous les champs!")
            return
        info_text_Show= "" 
        if NameCond(name) and EmailCond(email) and PhoneNumberCond(phone):
            NewContact = RechContact(name)
            if NewContact is not None and ContactExists(NewContact, name, email, phone):
                messagebox.showerror("Erreur", "Il existe déjà un contact avec ce nom!\nVeuillez choisir un nom différent.")
            else:
                messagebox.showinfo("Succès", 
                                f"Contact ajouté avec succès!\n\nNom: {name}\nEmail: {email}\nTéléphone: {phone}")
                AddContact(name, email, phone)
                entry_name.delete(0, tk.END)
                entry_email.delete(0, tk.END)
                entry_phone.delete(0, tk.END)
                entry_name.focus()
                window.destroy()
        else:
            if not NameCond(name):
                info_text_Show += info_text_Name
            if not EmailCond(email):
                info_text_Show += info_text_Email
            if not PhoneNumberCond(phone):
                info_text_Show += info_text_Phone
            messagebox.showerror("Erreur", "Veuillez corriger les erreurs:\n\n" + info_text_Show)

    submit_btn = tk.Button(button_frame,
                          text="ENREGISTRER",
                          font=("Arial", button_font_size, "bold"),
                          bg='#3498db',
                          fg='white',
                          activebackground='#2980b9',
                          activeforeground='white',
                          command=submit_data,
                          relief="flat",
                          bd=0,
                          padx=40,
                          pady=15,
                          cursor="hand2")
    submit_btn.pack(pady=5)
    
    def on_button_enter(e):
        submit_btn.config(bg='#2980b9')
    
    def on_button_leave(e):
        submit_btn.config(bg='#3498db')
    
    submit_btn.bind("<Enter>", on_button_enter)
    submit_btn.bind("<Leave>", on_button_leave)
    
    window.bind('<Return>', lambda event: submit_data())
    window.bind('<Escape>', lambda event: window.destroy())
    
    window.bind('1', lambda event: entry_name.focus())
    window.bind('2', lambda event: entry_email.focus())
    window.bind('3', lambda event: entry_phone.focus())
    
    def focus_next(event):
        event.widget.tk_focusNext().focus()
        return "break"
    
    def focus_prev(event):
        event.widget.tk_focusPrev().focus()
        return "break"
    
    entry_name.bind('<Down>', focus_next)
    entry_email.bind('<Down>', focus_next)
    entry_email.bind('<Up>', focus_prev)
    entry_phone.bind('<Up>', focus_prev)

    entry_name.focus()
    window.update_idletasks()
    
    return window

def AddContact(Name, Email, PhoneNumber):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(script_dir, "carnet.csv")
    if not os.path.exists(csv_path):
        with open(csv_path, "w", newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(["ID", "nom", "email", "number"])
            id_counter = 1
    with open(csv_path, "a", newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            with open(csv_path, "r", newline='', encoding='utf-8') as fr:
                reader = csv.reader(fr)
                rows = list(reader)
                if len(rows) > 1:
                    last_row = rows[-1]
                    try:
                        id_counter = int(last_row[0]) + 1
                    except:
                        id_counter = 1
                else:
                    id_counter = 1
            ID=id_counter
            writer.writerow([ID, Name, Email, PhoneNumber])


if __name__ == "__main__":
    app = AjouterContact()
    app.mainloop()