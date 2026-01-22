import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import os
import AddContact
import ModContact
import RechContact
import DelContact
import contact_enregistre
import EmptyAll

def Menu():
    choice = None 
    
    def get_choice():
        nonlocal choice  
        choice_input = entry.get().strip()
        if choice_input.isdigit() and 1 <= int(choice_input) <= 7:
            choice = int(choice_input)
            window.quit()
            window.destroy()
        else:
            messagebox.showerror("Erreur", "Veuillez entrer un nombre entre 1 et 7!")
            entry.delete(0, tk.END)
    
    def on_closing():
        nonlocal choice
        if messagebox.askokcancel("Quitter", "Êtes-vous sûr de vouloir quitter?"):
            choice = 7 
            window.quit()
            window.destroy()
    
    window = tk.Tk()
    window.title("Gestionnaire de Contacts")
    window.protocol("WM_DELETE_WINDOW", on_closing)
    
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    
    window.geometry(f"{screen_width}x{screen_height}")
    window.state('zoomed')
    
    bg_image = None
    bg_photo = None
    
    try:
        script_dir = os.path.dirname(os.path.abspath(__file__))
        jpeg_path = os.path.join(script_dir, "StarryNight.jpeg")
        
        if os.path.exists(jpeg_path):
            bg_image = Image.open(jpeg_path)
            bg_image = bg_image.resize((screen_width, screen_height), Image.Resampling.LANCZOS)
            bg_photo = ImageTk.PhotoImage(bg_image)
            
            canvas = tk.Canvas(window, width=screen_width, height=screen_height)
            canvas.pack(fill="both", expand=True)
            
            canvas.create_image(0, 0, image=bg_photo, anchor="nw")
            canvas.create_rectangle(0, 0, screen_width, screen_height, 
                                  fill="black", width=0, stipple="gray50", tags="overlay")
            

            main_frame_width =  screen_width -750
            main_frame_height = screen_height  -100
            

            container = tk.Frame(canvas, bg="#FFFFFF")
            container.place(relx=0.5, rely=0.5, anchor="center", 
                          width=main_frame_width, height=main_frame_height)
            
            scroll_canvas = tk.Canvas(container, bg="#F5F5F5", highlightthickness=0)
            scrollbar = tk.Scrollbar(container, orient="vertical", command=scroll_canvas.yview)
            scrollable_frame = tk.Frame(scroll_canvas, bg="#F5F5F5")
            
            scrollable_frame.bind(
                "<Configure>",
                lambda e: scroll_canvas.configure(scrollregion=scroll_canvas.bbox("all"))
            )
            
            scroll_canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
            scroll_canvas.configure(yscrollcommand=scrollbar.set)
            

            scrollbar.pack(side="right", fill="y")
            scroll_canvas.pack(side="left", fill="both", expand=True)
            
            main_frame = scrollable_frame
            
        else:
            print(f"Image not found at: {jpeg_path}")
            window.configure(bg="#96B1B3")
            
            main_frame_width =  screen_width -750
            main_frame_height = screen_height  -100
            
            container = tk.Frame(window, bg="#96B1B3")
            container.place(relx=0.5, rely=0.5, anchor="center",
                          width=main_frame_width, height=main_frame_height)
            
            scroll_canvas = tk.Canvas(container, bg="#96B1B3", highlightthickness=0)
            scrollbar = tk.Scrollbar(container, orient="vertical", command=scroll_canvas.yview)
            scrollable_frame = tk.Frame(scroll_canvas, bg="#96B1B3")
            
            scrollable_frame.bind(
                "<Configure>",
                lambda e: scroll_canvas.configure(scrollregion=scroll_canvas.bbox("all"))
            )
            
            scroll_canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
            scroll_canvas.configure(yscrollcommand=scrollbar.set)
            
            scrollbar.pack(side="right", fill="y")
            scroll_canvas.pack(side="left", fill="both", expand=True)
            
            main_frame = scrollable_frame
            
    except Exception as e:
        print(f"Error loading background image: {e}")
        window.configure(bg="#96B1B3")
        
        main_frame_width =  screen_width -750
        main_frame_height = screen_height  -100
        
        container = tk.Frame(window, bg="#96B1B3")
        container.place(relx=0.5, rely=0.5, anchor="center",
                       width=main_frame_width, height=main_frame_height)
        
        scroll_canvas = tk.Canvas(container, bg="#96B1B3", highlightthickness=0)
        scrollbar = tk.Scrollbar(container, orient="vertical", command=scroll_canvas.yview)
        scrollable_frame = tk.Frame(scroll_canvas, bg="#96B1B3")
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: scroll_canvas.configure(scrollregion=scroll_canvas.bbox("all"))
        )
        
        scroll_canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        scroll_canvas.configure(yscrollcommand=scrollbar.set)
        
        scrollbar.pack(side="right", fill="y")
        scroll_canvas.pack(side="left", fill="both", expand=True)
        
        main_frame = scrollable_frame
    
    if bg_photo is None:
        window.configure(bg="#FFFFFF")
        
        main_frame_width =  screen_width -750
        main_frame_height = screen_height  -100
        
        container = tk.Frame(window, bg="#FFFFFF")
        container.place(relx=0.5, rely=0.5, anchor="center",
                       width=main_frame_width, height=main_frame_height)
        
        scroll_canvas = tk.Canvas(container, bg="#76B4B8", highlightthickness=0)
        scrollbar = tk.Scrollbar(container, orient="vertical", command=scroll_canvas.yview)
        scrollable_frame = tk.Frame(scroll_canvas, bg="#76B4B8")
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: scroll_canvas.configure(scrollregion=scroll_canvas.bbox("all"))
        )
        
        scroll_canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        scroll_canvas.configure(yscrollcommand=scrollbar.set)
        
        scrollbar.pack(side="right", fill="y")
        scroll_canvas.pack(side="left", fill="both", expand=True)
        
        main_frame = scrollable_frame
    
 
    def _on_mousewheel(event):
        if hasattr(window, '_scroll_canvas'):
            window._scroll_canvas.yview_scroll(int(-1*(event.delta/120)), "units")
    

    if 'scroll_canvas' in locals():
        window._scroll_canvas = scroll_canvas
        window.bind_all("<MouseWheel>", _on_mousewheel)
    
    header_frame = tk.Frame(main_frame, bg="white")
    header_frame.pack(fill="x", pady=(10, 10), padx=20)
    

    title_font_size = min(36, int(screen_height * 0.04))  
    subtitle_font_size = min(20, int(screen_height * 0.022)) 

    option_font_size = min(20, int(screen_height * 0.02))  
    input_font_size = min(18, int(screen_height * 0.018))
    button_font_size = min(20, int(screen_height * 0.02)) 
    
    Title = tk.Label(header_frame, 
                    text="🌌 Gestionnaire de Contacts🌌", 
                    fg="#6eb4f9", 
                    bg="#FFFFFF", 
                    font=("Times New Roman", title_font_size, "bold"))
    Title.pack(pady=10)
    
    subtitle = tk.Label(header_frame,
                       text="Que voulez-vous faire ?",
                       fg="#00c9d7",
                       bg="#FFFFFF",
                       font=("Arial", subtitle_font_size, "italic"))
    subtitle.pack(pady=3)
    
    

    options_frame = tk.Frame(main_frame, bg="white", relief="solid", bd=1)
    options_frame.pack(fill="both", expand=True, padx=10, pady=5)
    
    shadow_frame = tk.Frame(options_frame, bg="#e0e0e0")
    shadow_frame.place(x=3, y=3, relwidth=1, relheight=1)
    shadow_frame.lower()
    
    # Fixed option list with consistent spacing
    option_list = [
        "1. ➕  Ajouter un contact",
        "2. ✏️   Modifier un contact", 
        "3. 🔍  Rechercher un contact",
        "4. ❌  Supprimer un contact",
        "5. 📋  Voir la liste des contacts",
        "6. 🗑️  Effacer l'ensemble des contacts",
        "7. 🚪  Quitter"
    ]
    
    option_labels = []
    
    for i, option_text in enumerate(option_list):
        # Create a fixed frame for each option with consistent width
        option_frame = tk.Frame(options_frame, bg="white", relief="flat", bd=0, 
                               height=50)  # Fixed height
        option_frame.pack(fill="x", padx=20, pady=2)
        option_frame.pack_propagate(False) # Prevent frame from resizing to fit content
        
        # Use a fixed width label with consistent alignment
        option_label = tk.Label(option_frame,
                               text=option_text,
                               font=("Arial", option_font_size),
                               bg="white",
                               fg="#0080ff",
                               anchor="w",
                               justify="left",
                               cursor="hand2" if i < 7 else "arrow",
                               width=40)  # Fixed width for all options
        option_label.pack(fill="x", padx=15, pady=10)
        
        option_labels.append(option_label)
        
        if i < 7:
            option_label.bind("<Button-1>", lambda e, idx=i+1: select_option(idx))
            
            option_label.bind("<Enter>", 
                            lambda e, label=option_label: label.config(bg="#f0f8ff", fg="#3498db"))
            option_label.bind("<Leave>", 
                            lambda e, label=option_label: label.config(bg="white", fg="#2c3e50"))
    
    def select_option(option_num):
        nonlocal choice
        entry.delete(0, tk.END)
        entry.insert(0, str(option_num))
        get_choice()
    
    input_frame = tk.Frame(main_frame, bg="")
    input_frame.pack(fill="x", pady=10, padx=30)
    
    input_label = tk.Label(input_frame,
                          text="Entrez votre choix (1-7):",
                          font=("Arial", input_font_size),
                          bg="white",
                          fg="#2c3e50")
    input_label.pack(pady=5)
    
    entry = tk.Entry(input_frame,
                    width=5,
                    font=("Arial", button_font_size, "bold"),
                    bg='#ffffff',
                    fg='#2c3e50',
                    relief="solid",
                    bd=1,
                    justify='center')
    entry.pack(pady=3, ipady=2)
    
    button = tk.Button(input_frame,
                      text="VALIDER",
                      font=("Arial", button_font_size, "bold"),
                      bg='#3498db',
                      fg='white',
                      activebackground='#2980b9',
                      activeforeground='white',
                      command=get_choice,
                      relief="flat",
                      bd=0,
                      padx=40,
                      pady=12,
                      cursor="hand2")
    button.pack(pady=10)
    
    def on_button_enter(e):
        button.config(bg='#2980b9')
    
    def on_button_leave(e):
        button.config(bg='#3498db')
    
    button.bind("<Enter>", on_button_enter)
    button.bind("<Leave>", on_button_leave)
    
    for i in range(1, 8):
        window.bind(str(i), lambda e, num=i: select_option(num))
    
    entry.bind('<Return>', lambda event: get_choice())
    window.bind('<Escape>', lambda event: on_closing())
    
    entry.focus()
    
    window.mainloop()

    if choice == 1:
        app = AddContact.AjouterContact()
        app.mainloop()
        Menu()
    elif choice == 2:
        app = ModContact.ModifierContact()
        app.mainloop()
        Menu()
    elif choice == 3:
        app = RechContact.RechercherContact()
        app.mainloop()
        Menu()
    elif choice == 4:
        app = DelContact.SupprimerContact()
        app.mainloop()
        Menu()
    elif choice == 5:
        app = contact_enregistre.AfficherContacts()
        app.mainloop()
        Menu()
    elif choice == 6:
        app = EmptyAll.ViderContacts()
        app.mainloop()
        Menu()
    elif choice == 7:
        messagebox.showinfo("Au revoir!", "Merci d'avoir utilisé le Gestionnaire de Contacts!")
    
    return choice

if __name__ == "__main__":
    choice = Menu()