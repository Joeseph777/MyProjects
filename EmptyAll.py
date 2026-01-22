import csv
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import os

def ViderContacts():
    window = tk.Tk()
    window.title("Vider Tous les Contacts")
    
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
        jpeg_path = os.path.join(script_dir, "Schocked.jpg")
        if os.path.exists(jpeg_path):
            bg_image = Image.open(jpeg_path)
            bg_image = bg_image.resize((screen_width, screen_height), Image.Resampling.LANCZOS)
            bg_photo = ImageTk.PhotoImage(bg_image)
            
            canvas = tk.Canvas(window, width=screen_width, height=screen_height)
            canvas.pack(fill="both", expand=True)
            
            canvas.create_image(0, 0, image=bg_photo, anchor="nw")
            canvas.create_rectangle(0, 0, screen_width, screen_height, 
                                  fill="black", width=0, stipple="gray50", tags="overlay")
            
            # Create main container
            main_frame_width = screen_width - 700
            main_frame_height = screen_height - 100
            
            container = tk.Frame(canvas, bg="", relief="solid", bd=2)
            container.place(relx=0.5, rely=0.5, anchor="center", 
                          width=main_frame_width, height=main_frame_height)
            
            main_frame = container
            
        else:
            print(f"Image not found at: {jpeg_path}")
            window.configure(bg="#96B1B3")
            
            main_frame_width = screen_width - 700
            main_frame_height = screen_height - 100
            
            container = tk.Frame(window, bg="#96B1B3")
            container.place(relx=0.5, rely=0.5, anchor="center",
                          width=main_frame_width, height=main_frame_height)
            
            main_frame = container
            
    except Exception as e:
        print(f"Error loading background image: {e}")
        window.configure(bg="#96B1B3")
        
        main_frame_width = screen_width - 700
        main_frame_height = screen_height - 100
        
        container = tk.Frame(window, bg="#96B1B3")
        container.place(relx=0.5, rely=0.5, anchor="center",
                       width=main_frame_width, height=main_frame_height)
        
        main_frame = container
    
    if bg_photo is None:
        window.configure(bg="#FFFFFF")
        
        main_frame_width = screen_width - 700
        main_frame_height = screen_height - 100
        
        container = tk.Frame(window, bg="#FFFFFF")
        container.place(relx=0.5, rely=0.5, anchor="center",
                       width=main_frame_width, height=main_frame_height)
        
        main_frame = container
        main_frame.configure(bg="#96B1B3")
    else:
        window.bg_photo = bg_photo
    

    title_font_size = min(32, int(screen_height * 0.035))
    warning_font_size = min(20, int(screen_height * 0.022))
    label_font_size = min(16, int(screen_height * 0.018))
    entry_font_size = min(14, int(screen_height * 0.016))
    button_font_size = min(18, int(screen_height * 0.02))
    
    header_frame = tk.Frame(main_frame, bg="white")
    header_frame.pack(fill="x", pady=(5, 5), padx=20)
    
    title = tk.Label(header_frame, 
                    text="🗑️ Vider Tous les Contacts", 
                    fg='#2c3e50', 
                    bg="white", 
                    font=("Times New Roman", title_font_size, "bold"))
    title.pack(pady=10)
    
    subtitle = tk.Label(header_frame,
                       text="ATTENTION: Action irréversible",
                       fg='#e74c3c',
                       bg="white",
                       font=("Arial", int(title_font_size * 0.7), "bold"))
    subtitle.pack(pady=5)
    

    warning_frame = tk.Frame(main_frame, bg="", relief="solid", bd=1)
    warning_frame.pack(fill="both", expand=True, padx=20, pady=(0, 5))
    

    content_frame = tk.Frame(warning_frame, bg="")
    content_frame.pack(fill="both", expand=True, padx=5, pady=0)
    
    
    danger_frame = tk.Frame(content_frame, bg="white")
    danger_frame.pack(pady=3)
    
    danger_icon = tk.Label(danger_frame,
                          text="⚠️",
                          font=("Arial", 40),
                          bg="white",
                          fg='#e74c3c')
    danger_icon.pack()
    
    warning_text = tk.Label(danger_frame,
                          text="SUPPRESSION DE LA TOTALITÉ DES CONTACTS",
                          font=("Arial", warning_font_size, "bold"),
                          bg="white",
                          fg='#e74c3c',
                          justify='center')
    warning_text.pack(pady=10)
    
    details_frame = tk.Frame(content_frame, bg="white")
    details_frame.pack(fill="x", pady=5)
    
    details_text = """Cette action va :
• Supprimer TOUS les contacts de votre carnet
• Réinitialiser le fichier carnet.csv
• Être COMPLÈTEMENT irréversible

Êtes-vous ABSOLUMENT sûr de vouloir continuer ?"""
    
    details_label = tk.Label(details_frame,
                           text=details_text,
                           font=("Arial", int(label_font_size * 1.1)),
                           bg="#fff3cd",
                           fg='#856404',
                           justify="left",
                           relief="solid",
                           bd=1,
                           padx=20,
                           pady=3)
    details_label.pack(fill="x")
    
    input_frame = tk.Frame(content_frame, bg="white")
    input_frame.pack(fill="x", pady=10)
    
    input_label = tk.Label(input_frame,
                          text="Entrez 'O' pour Oui ou 'N' pour Non:",
                          font=("Arial", label_font_size, "bold"),
                          bg="white",
                          fg='#2c3e50')
    input_label.pack(pady=(0, 5))
    
    entry_frame = tk.Frame(input_frame, bg="white")
    entry_frame.pack()
    
    entry_var = tk.StringVar()
    entry = tk.Entry(entry_frame,
                    width=5,
                    
                    font=("Arial", entry_font_size * 2, "bold"),
                    bg='#f8f9fa',
                    fg='#2c3e50',
                    relief="solid",
                    bd=2,
                    justify='center',
                    textvariable=entry_var)
    entry.pack(pady=4, ipady=10)
    
    button_frame = tk.Frame(main_frame, bg="")
    button_frame.pack(fill="x", pady=(0, 30), padx=50)
    
    def process_choice():
        choice = entry_var.get().strip().upper()
        
        if choice == 'O':
            if messagebox.askyesno("Dernière confirmation", 
                                  "⚠️ DERNIER AVERTEMENT ⚠️\n\n"
                                  "Vous êtes sur le point de supprimer TOUS vos contacts.\n"
                                  "Cette action ne peut PAS être annulée.\n\n"
                                  "Confirmez-vous définitivement la suppression ?"):
                success = EmptyAll()
                if success:
                    messagebox.showinfo("Succès", "✅ Le carnet a été vidé avec succès!\n\nTous les contacts ont été supprimés.")
                    window.destroy()
                else:
                    messagebox.showerror("Erreur", "❌ Une erreur s'est produite lors de la suppression.")

        
        elif choice == 'N':
            messagebox.showinfo("Annulé", "✅ Opération annulée.\n\nVos contacts sont en sécurité.")
            window.destroy()
        
        else:
            messagebox.showerror("Erreur", "❌ Veuillez entrer 'O' pour Oui ou 'N' pour Non!")
            entry_var.set("")
            entry.focus()
    
    validate_btn = tk.Button(button_frame,
                           text="VALIDER",
                           font=("Arial", button_font_size, "bold"),
                           bg='#e74c3c',
                           fg='white',
                           activebackground='#c0392b',
                           activeforeground='white',
                           command=process_choice,
                           relief="flat",
                           bd=0,
                           padx=40,
                           pady=12,
                           cursor="hand2")
    validate_btn.pack(pady=10)
    
    def on_button_enter(e):
        validate_btn.config(bg='#c0392b')
    
    def on_button_leave(e):
        validate_btn.config(bg='#e74c3c')
    
    validate_btn.bind("<Enter>", on_button_enter)
    validate_btn.bind("<Leave>", on_button_leave)
    
    window.bind('<Return>', lambda event: process_choice())
    window.bind('<Escape>', lambda event: window.destroy())
    
    entry.focus()
    
    def on_key_release(event):
        current_text = entry_var.get()
        if len(current_text) > 1:
            entry_var.set(current_text[0].upper())
        elif len(current_text) == 1:
            entry_var.set(current_text[0].upper())
    
    entry.bind('<KeyRelease>', on_key_release)
    
    window.update_idletasks()
    
    return window

def EmptyAll():
    try:
        with open("carnet.csv", "w", newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['ID','nom', 'email', 'number'])
        return True
    except Exception as e:
        messagebox.showerror("Erreur", f"❌ Erreur lors de la suppression:\n{str(e)}")
        return False

if __name__ == "__main__":
    app = ViderContacts()
    app.mainloop()