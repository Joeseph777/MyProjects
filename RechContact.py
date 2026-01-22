import csv
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import os
from Conditions import NameCond

def RechercherContact():
    window = tk.Tk()
    window.title("Rechercher un Contact")
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()

    window.geometry(f"{screen_width}x{screen_height}")
    window.state('zoomed')
    
    bg_image = None
    bg_photo = None
    
    try:
        script_dir = os.path.dirname(os.path.abspath(__file__))
        jpeg_path = os.path.join(script_dir, "Sherlock.jpeg")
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
        # Keep reference to prevent garbage collection
        window.bg_photo = bg_photo
    
    title_font_size = min(32, int(screen_height * 0.035))
    label_font_size = min(16, int(screen_height * 0.018))
    entry_font_size = min(14, int(screen_height * 0.016))
    button_font_size = min(18, int(screen_height * 0.02))
    
    header_frame = tk.Frame(main_frame, bg="")
    header_frame.pack(fill="x", pady=(10, 10), padx=20)
    
    title = tk.Label(header_frame, 
                    text="🔍 Rechercher un Contact", 
                    fg='#2c3e50', 
                    bg="white", 
                    font=("Times New Roman", title_font_size, "bold"))
    title.pack(pady=10)
    
    subtitle = tk.Label(header_frame,
                       text="Trouvez un contact par son nom",
                       fg='#7f8c8d',
                       bg="white",
                       font=("Arial", int(title_font_size * 0.7), "italic"))
    subtitle.pack(pady=5)

    search_frame = tk.Frame(main_frame, bg="", relief="solid", bd=1)
    search_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))
   
    

    content_frame = tk.Frame(search_frame, bg="")
    content_frame.pack(fill="both", expand=True, padx=40, pady=10)
    
    icon_frame = tk.Frame(content_frame, bg="white")
    icon_frame.pack(pady=(0, 5))
    
    search_icon = tk.Label(icon_frame,
                          text="🔍",
                          font=("Arial", 48),
                          bg="white",
                          fg='#3498db')
    search_icon.pack()
    
    # Name field
    name_frame = tk.Frame(content_frame, bg="")
    name_frame.pack(fill="x", pady=20)
    
    label_name = tk.Label(name_frame, 
                         text="Entrez le nom:", 
                         font=("Arial", label_font_size, "bold"), 
                         bg="white", 
                         fg='#2c3e50',
                         width=20,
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
    
    info_frame = tk.Frame(content_frame, bg="white")
    info_frame.pack(fill="x", pady=5)
    
    info_text = """Conditions pour la recherche:
• 3-20 caractères (lettres, espaces, tirets)
• La recherche est sensible à la casse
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
    button_frame.pack(fill="x", pady=(0, 10), padx=50)
    
    def UseData():
        name = entry_name.get().strip()
        
        if not name:
            messagebox.showerror("Erreur", "Veuillez entrer un nom!")
            return
            
        if NameCond(name):
            person = RechContact(name)
            if person != None and len(person) > 0:  
                result_text = f"✅ Contact Trouvé!\n\n"
                for person in person:
                    result_text += f"ID: {person['ID']}\n"
                    result_text += f"👤 Nom: {person['nom']}\n"
                    result_text += f"📧 Email: {person['email']}\n"
                    result_text += f"📞 Téléphone: {person['number']}"
                    result_text += "\n" + "─" * 40 + "\n"
                
                messagebox.showinfo("Contact Trouvé", result_text)
                window.destroy()
            else: 
                messagebox.showerror("Contact introuvable", 
                                   "❌ Aucun contact trouvé avec ce nom!\n\n"
                                   "Vérifiez l'orthographe et la casse.")
        else:
            messagebox.showerror("Erreur", "❌ Nom invalide!\n\n" + info_text)
    
    
    search_btn = tk.Button(button_frame,
                          text="RECHERCHER",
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
    search_btn.pack(pady=5)
    def on_button_enter(e):
        search_btn.config(bg='#2980b9')
    
    def on_button_leave(e):
        search_btn.config(bg='#3498db')
    
    search_btn.bind("<Enter>", on_button_enter)
    search_btn.bind("<Leave>", on_button_leave)
    
    window.bind('<Return>', lambda event: UseData())
    window.bind('<Escape>', lambda event: window.destroy())
    
    entry_name.focus()
    
    window.update_idletasks()
    
    return window

def RechContact(Name):
    try:
        with open("carnet.csv", "r", newline='', encoding='utf-8') as f:
            contacts = list(csv.DictReader(f))
        ListResult = []
        for person in contacts:
            if Name.strip().upper() in person['nom'].strip().upper():
                ListResult.append(person)
        
        return ListResult
    
    except FileNotFoundError:
        messagebox.showerror("Erreur", "❌ Le fichier carnet.csv n'existe pas!")
        return None
    except Exception as e:
        messagebox.showerror("Erreur", f"❌ Erreur lors de la recherche:\n{str(e)}")
        return None

if __name__ == "__main__":
    app = RechercherContact()
    app.mainloop()