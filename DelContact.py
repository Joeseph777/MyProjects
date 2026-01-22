import csv
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import os
from Conditions import NameCond
from RechContact import RechContact

def SupprimerContact():
    window = tk.Tk()
    window.title("Supprimer un Contact")
    
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    

    window.geometry(f"{screen_width}x{screen_height}")
    window.state('zoomed')
    
    bg_image = None
    bg_photo = None
    
    try:
        script_dir = os.path.dirname(os.path.abspath(__file__))
        jpeg_path = os.path.join(script_dir, "Sunflowers.jpg")
        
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
            
            main_frame_width = screen_width - 200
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
        
        main_frame_width = screen_width - 200
        main_frame_height = screen_height - 100
        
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
    header_frame.pack(fill="x", pady=(20, 20), padx=20)
    
    title = tk.Label(header_frame, 
                    text="❌ Supprimer un Contact", 
                    fg='#2c3e50', 
                    bg="white", 
                    font=("Times New Roman", title_font_size, "bold"))
    title.pack(pady=10)
    
    subtitle = tk.Label(header_frame,
                       text="Entrez le nom du contact à supprimer",
                       fg='#7f8c8d',
                       bg="white",
                       font=("Arial", int(title_font_size * 0.7), "italic"))
    subtitle.pack(pady=5)
    
    form_frame = tk.Frame(main_frame, bg="#FFFFFF", relief="solid", bd=1)
    form_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))
    
    
    content_frame = tk.Frame(form_frame, bg="white")
    content_frame.pack(fill="both", expand=True, padx=40, pady=40)
    
    warning_label = tk.Label(content_frame,
                           text="⚠️ ATTENTION: Cette action est irréversible!",
                           font=("Arial", int(label_font_size * 1.1), "bold"),
                           bg="#fff3cd",
                           fg='#856404',
                           relief="solid",
                           bd=1,
                           padx=15,
                           pady=10)
    warning_label.pack(pady=(0, 30))
    
    name_frame = tk.Frame(content_frame, bg="white")
    name_frame.pack(fill="x", pady=20)
    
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
    
    info_frame = tk.Frame(content_frame, bg="white")
    info_frame.pack(fill="x", pady=20)
    
    info_text = """Conditions pour le nom:
• 3-20 caractères (lettres, espaces, tirets)
• Doit correspondre exactement au nom enregistré"""
    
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
        
        if not name:
            messagebox.showerror("Erreur", "Veuillez entrer un nom!")
            return
            
        if NameCond(name):
            success = RechContact(name)
            if success:
                if messagebox.askyesno("Confirmation", 
                                      f"Êtes-vous ABSOLUMENT sûr de vouloir supprimer le contact '{name}'?\n\nCette action ne peut pas être annulée!"):
                    if DelContact(name):
                        messagebox.showinfo("Succès", f"✅ Le contact '{name}' a été supprimé du carnet avec succès!")
                        window.destroy()
                    else:
                        messagebox.showerror("Erreur", "Une erreur s'est produite lors de la suppression. Veuillez réessayer!")
            else:
                messagebox.showerror("Erreur", "❌ Contact introuvable!\n\nVérifiez l'orthographe du nom.")
        else:
            messagebox.showerror("Erreur", "❌ Nom invalide!\n\n" + info_text)

    delete_btn = tk.Button(button_frame,
                          text="SUPPRIMER",
                          font=("Arial", button_font_size, "bold"),
                          bg='#e74c3c',
                          fg='white',
                          activebackground='#c0392b',
                          activeforeground='white',
                          command=UseData,
                          relief="flat",
                          bd=0,
                          padx=40,
                          pady=15,
                          cursor="hand2")
    delete_btn.pack(pady=10)
    def on_button_enter(e):
        delete_btn.config(bg='#c0392b')
    
    def on_button_leave(e):
        delete_btn.config(bg='#e74c3c')
    
    delete_btn.bind("<Enter>", on_button_enter)
    delete_btn.bind("<Leave>", on_button_leave)
    window.bind('<Return>', lambda event: UseData())
    window.bind('<Escape>', lambda event: window.destroy())
    
    entry_name.focus()
    window.update_idletasks()
    
    return window

def DelContact(Name):
    try:
        with open("carnet.csv", "r", newline='', encoding='utf-8') as f:
            contacts = list(csv.DictReader(f))
        
        found = False
        NewContacts = []
    
        for person in contacts:
            if person['nom'] == Name:
                found = True
            else:
                NewContacts.append(person)
        
        if found:
            with open(fr"C:\Users\Barat\Desktop\run\Mini-Projet Python\carnet.csv", "w", newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=['nom', 'email', 'number'])
                writer.writeheader()
                writer.writerows(NewContacts)
            return True
        else:
            return False
            
    except FileNotFoundError:
        messagebox.showerror("Erreur", "❌ Le fichier carnet.csv n'existe pas!")
        return False
    except Exception as e:
        messagebox.showerror("Erreur", f"❌ Erreur lors de la suppression:\n{str(e)}")
        return False

if __name__ == "__main__":
    app = SupprimerContact()
    app.mainloop()