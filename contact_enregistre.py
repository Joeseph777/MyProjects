import csv
import tkinter as tk
from tkinter import scrolledtext, messagebox
from PIL import Image, ImageTk
import os

def AfficherContacts():
    window = tk.Tk()
    window.title("Liste des Contacts")
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    window.geometry(f"{screen_width}x{screen_height}")
    window.state('zoomed')
    
    bg_image = None
    bg_photo = None
    
    try:
        script_dir = os.path.dirname(os.path.abspath(__file__))
        jpeg_path = os.path.join(script_dir, "AmandierEnFleurs.jpg")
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
        
        main_frame_width = screen_width - 800
        main_frame_height = screen_height - 50
        
        container = tk.Frame(window, bg="#FFFFFF")
        container.place(relx=0.5, rely=0.5, anchor="center",
                       width=main_frame_width, height=main_frame_height)
        
        main_frame = container
        main_frame.configure(bg="#96B1B3")
    else:

        window.bg_photo = bg_photo

    
    

    title_font_size = min(32, int(screen_height * 0.035))
    text_font_size = min(28, int(screen_height * 0.02))
    button_font_size = min(20, int(screen_height * 0.02))
    

    
    header_frame = tk.Frame(main_frame, bg="white")
    header_frame.pack(fill="x", pady=(5, 5), padx=10)
    
    title = tk.Label(header_frame, 
                    text="📋 Liste des Contacts", 
                    fg='#2c3e50', 
                    bg="white", 
                    font=("Times New Roman", title_font_size, "bold"))
    title.pack(pady=5)
    
    subtitle = tk.Label(header_frame,
                       text="Tous les contacts enregistrés",
                       fg='#7f8c8d',
                       bg="white",
                       font=("Arial", int(title_font_size * 0.7), "italic"))
    subtitle.pack(pady=5)

    button_frame = tk.Frame(main_frame, bg="")
    button_frame.pack(fill="x", pady=10, padx=50)
    close_btn = tk.Button(button_frame,
                         text="FERMER",
                         font=("Arial", button_font_size, "bold"),
                         bg='#e74c3c',
                         fg='white',
                         activebackground='#c0392b',
                         activeforeground='white',
                         command=window.destroy,
                         relief="flat",
                         bd=5,
                         padx=20,
                         pady=8,
                         cursor="hand2")
    close_btn.pack(pady=10)
    
    
    content_frame = tk.Frame(main_frame, bg="#FFFFFF", relief="solid", bd=1)
    content_frame.pack(fill="both", expand=True, padx=20, pady=(0, 5))
    text_frame = tk.Frame(content_frame, bg="white")
    text_frame.pack(fill="both", expand=True, padx=20, pady=20)

    text_area = scrolledtext.ScrolledText(text_frame, 
                                         wrap=tk.WORD,
                                         font=("Consolas", text_font_size),
                                         bg='#f8f9fa',
                                         fg='#2c3e50',
                                         relief="solid",
                                         bd=2,
                                         spacing1=2, 
                                         spacing3=1,  
                                         padx=5,
                                         pady=5)
    text_area.pack(fill="both", expand=True)
    

    contacts_text = contact_enregistre()
    
    if contacts_text:
        text_area.insert(tk.INSERT, contacts_text)
    else:
        text_area.insert(tk.INSERT, "Aucun contact enregistré.")
        
    
    text_area.config(state=tk.DISABLED)
    
    
    def on_button_enter(e):
        close_btn.config(bg='#c0392b')
    
    def on_button_leave(e):
        close_btn.config(bg='#e74c3c')
    
    close_btn.bind("<Enter>", on_button_enter)
    close_btn.bind("<Leave>", on_button_leave)
    
    window.bind('<Escape>', lambda event: window.destroy())
    window.bind('<Return>', lambda event: window.destroy())
    

    window.focus()
    window.update_idletasks()
    
    return window

def contact_enregistre():
    try:
        ch = ""
        with open("carnet.csv", "r", newline='', encoding='utf-8') as f:
            reader = csv.reader(f)
            header = next(reader, None)
            
            if header is None:
                return "Aucun contact enregistré."
            
            contacts = list(reader)
            
            if not contacts:
                return "Aucun contact enregistré."

            for i, person in enumerate(contacts, 1):
                if len(person) >= 3:
                    ch += f"{person[0]}. 👤 {person[1]}\n"
                    ch += f"   📧 {person[2]}\n"
                    ch += f"   📞 {person[3]}\n"
                    ch += "   " + "─" * 40 + "\n"
        
        return ch
        
    except FileNotFoundError:
        return "Le fichier carnet.csv n'existe pas!\n\nVeuillez d'abord ajouter des contacts."
    except Exception as e:
        return f"Erreur lors de la lecture des contacts:\n{str(e)}"


if __name__ == "__main__":
    app = AfficherContacts()
    app.mainloop()