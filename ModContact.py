import csv
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import os
from Conditions import NameCond, EmailCond, PhoneNumberCond

def ModifierContact():
    window = tk.Tk()
    window.title("Modifier un Contact")
    
    # Get screen dimensions
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    
    # Make window fullscreen (maximized)
    window.geometry(f"{screen_width}x{screen_height}")
    window.state('zoomed')
    
    bg_image = None
    bg_photo = None
    
    try:
        script_dir = os.path.dirname(os.path.abspath(__file__))
        jpeg_path = os.path.join(script_dir, "TheSchoolOfAthens.jpg")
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
            main_frame_height = screen_height - 50
            
            container = tk.Frame(canvas, bg="#F5F5F5", relief="solid", bd=2)
            container.place(relx=0.5, rely=0.5, anchor="center", 
                          width=main_frame_width, height=main_frame_height)
            
            main_frame = container
            
        else:
            print(f"Image not found at: {jpeg_path}")
            window.configure(bg="#96B1B3")
            
            main_frame_width = screen_width - 700
            main_frame_height = screen_height - 50
            
            container = tk.Frame(window, bg="#96B1B3")
            container.place(relx=0.5, rely=0.5, anchor="center",
                          width=main_frame_width, height=main_frame_height)
            
            main_frame = container
            
    except Exception as e:
        print(f"Error loading background image: {e}")
        window.configure(bg="#96B1B3")
        
        main_frame_width = screen_width - 700
        main_frame_height = screen_height - 50
        
        container = tk.Frame(window, bg="#96B1B3")
        container.place(relx=0.5, rely=0.5, anchor="center",
                       width=main_frame_width, height=main_frame_height)
        
        main_frame = container
    
    if bg_photo is None:
        window.configure(bg="#FFFFFF")
        
        main_frame_width = screen_width - 700
        main_frame_height = screen_height - 50
        
        container = tk.Frame(window, bg="#FFFFFF")
        container.place(relx=0.5, rely=0.5, anchor="center",
                       width=main_frame_width, height=main_frame_height)
        
        main_frame = container
        main_frame.configure(bg="#96B1B3")
    else:
        
        window.bg_photo = bg_photo
    

    title_font_size = min(32, int(screen_height * 0.035))
    label_font_size = min(16, int(screen_height * 0.018))
    entry_font_size = min(14, int(screen_height * 0.016))
    button_font_size = min(18, int(screen_height * 0.02))
    
    header_frame = tk.Frame(main_frame, bg="white")
    header_frame.pack(fill="x", pady=(5, 5), padx=20)
    
    title = tk.Label(header_frame, 
                    text="✏️ Modifier un Contact", 
                    fg='#2c3e50', 
                    bg="white", 
                    font=("Times New Roman", title_font_size, "bold"))
    title.pack(pady=10)
    
    subtitle = tk.Label(header_frame,
                       text="Mettez à jour les informations d'un contact existant",
                       fg='#7f8c8d',
                       bg="white",
                       font=("Arial", int(title_font_size * 0.7), "italic"))
    subtitle.pack(pady=5)
    
    form_frame = tk.Frame(main_frame, bg="#FEFFFF", relief="solid", bd=1)
    form_frame.pack(fill="both", expand=True, padx=20, pady=(0, 5))
    
    
    
    content_frame = tk.Frame(form_frame, bg="white")
    content_frame.pack(fill="both", expand=True, padx=10, pady=5)
    
    
    name_frame = tk.Frame(content_frame, bg="white")
    name_frame.pack(fill="x", pady=15)
    
    label_name = tk.Label(name_frame, 
                         text="Nom du contact:", 
                         font=("Arial", label_font_size, "bold"), 
                         bg="white", 
                         fg='#2c3e50',
                         width=20,
                         anchor="w")
    label_name.pack(side="left", padx=(0, 15))
    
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
                         text="Nouvel Email:", 
                         font=("Arial", label_font_size, "bold"), 
                         bg="white",  
                         fg='#2c3e50',
                         width=20,
                         anchor="w")
    label_email.pack(side="left", padx=(0, 15))
    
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
                         text="Nouveau Téléphone:", 
                         font=("Arial", label_font_size, "bold"), 
                         bg="white", 
                         fg='#2c3e50',
                         width=20,
                         anchor="w")
    label_phone.pack(side="left", padx=(0, 15))
    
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
    info_frame.pack(fill="x", pady=5)
    
    info_text = """Conditions:
• Nom: 3-20 caractères (doit correspondre à un contact existant)
• Email: doit contenir '@' et un domaine valide
• Téléphone: 8 chiffres"""
    
    info_label = tk.Label(info_frame,
                         text=info_text,
                         font=("Arial", int(label_font_size * 0.9)),
                         bg="#f8f9fa",
                         fg='#7f8c8d',
                         justify="left",
                         relief="solid",
                         bd=1,
                         padx=15,
                         pady=10)
    info_label.pack(fill="x")

    button_frame = tk.Frame(main_frame, bg="")
    button_frame.pack(fill="x", pady=(0, 30), padx=50)
    
    def UseData():
        name = entry_name.get().strip()
        email = entry_email.get().strip()
        phone = entry_phone.get().strip()
        
        if not all([name, email, phone]):
            messagebox.showerror("Erreur", "Veuillez remplir tous les champs!")
            return
            
        if NameCond(name) and EmailCond(email) and PhoneNumberCond(phone):
            success = ModContact(name, email, phone)
            if success:
                messagebox.showinfo("Succès", f"✅ Contact '{name}' modifié avec succès!\n\nEmail: {email}\nTéléphone: {phone}")
                window.destroy()
            else:
                messagebox.showerror("Erreur", "❌ Contact non trouvé!\n\nVérifiez l'orthographe du nom.")
        else:
            messagebox.showerror("Erreur", "❌ Veuillez corriger les erreurs:\n\n" + info_text)
    
    # Modify button with hover effects
    modify_btn = tk.Button(button_frame,
                          text="MODIFIER",
                          font=("Arial", button_font_size, "bold"),
                          bg='#3498db',
                          fg='white',
                          activebackground='#2980b9',
                          activeforeground='white',
                          command=UseData,
                          relief="flat",
                          bd=0,
                          padx=40,
                          pady=12,
                          cursor="hand2")
    modify_btn.pack(pady=10)
    
    # Add button hover effect
    def on_button_enter(e):
        modify_btn.config(bg='#2980b9')
    
    def on_button_leave(e):
        modify_btn.config(bg='#3498db')
    
    modify_btn.bind("<Enter>", on_button_enter)
    modify_btn.bind("<Leave>", on_button_leave)
    
    # Keyboard shortcuts
    window.bind('<Return>', lambda event: UseData())
    window.bind('<Escape>', lambda event: window.destroy())
    
    # Keyboard navigation between fields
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
    
    # Shortcuts for quick field navigation
    window.bind('1', lambda event: entry_name.focus())
    window.bind('2', lambda event: entry_email.focus())
    window.bind('3', lambda event: entry_phone.focus())
    
    # Set focus to name field
    entry_name.focus()
    
    # Center the window
    window.update_idletasks()
    
    return window

def ModContact(Name, Email, PhoneNumber):
    try:
        with open("carnet.csv", "r", newline='', encoding='utf-8') as f:
            contacts = list(csv.DictReader(f))
        
        found = False
        for person in contacts:
            if person['nom'] == Name:
                found = True
                person['email'] = Email
                person['number'] = PhoneNumber
                break
        
        if found:
            with open("carnet.csv", "w", newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=['nom', 'email', 'number'])
                writer.writeheader()
                writer.writerows(contacts)
            return True
        else:
            return False
            
    except FileNotFoundError:
        messagebox.showerror("Erreur", "❌ Le fichier carnet.csv n'existe pas!")
        return False
    except Exception as e:
        messagebox.showerror("Erreur", f"❌ Erreur lors de la modification:\n{str(e)}")
        return False

if __name__ == "__main__":
    app = ModifierContact()
    app.mainloop()