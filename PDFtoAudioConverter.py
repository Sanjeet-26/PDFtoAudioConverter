import tkinter as tk
from tkinter import filedialog
from tkinter import messagebox
from gtts import gTTS
import pdfplumber

#create window

root=tk.Tk()
root.minsize(width=300,height=420)
root.maxsize(width=300,height=420)

canva1=tk.Canvas(root, width=300, height=420, bg="#1e1e2f", highlightthickness=0)
canva1.pack()

# Card Frame
card = tk.Frame(root, bg="#2a2a40", width=260, height=360)


##create heading or tittle

title = tk.Label(
    card,
    text="PDF to Audio",
    bg="#2a2a40",
    fg="white",
    font=("Helvetica", 18, "bold")
)
title.pack(pady=(20, 5))

subtitle = tk.Label(
    card,
    text="Convert PDF files into spoken audio",
    bg="#2a2a40",
    fg="#bbbbbb",
    font=("Helvetica", 10)
)
subtitle.pack(pady=(0, 25))
canva1.create_window(150, 210, window=card)
final = ""
pdf_checker = None


##get Pdf File

def get_pdf():
    global final
    global pdf_checker

    try:
        import_file_path=filedialog.askopenfilename()
        
        if(str(import_file_path).endswith(".pdf")):
            pdf=pdfplumber.open(import_file_path)
            pdf_checker=pdf

            n=len(pdf.pages)
            
            for page in range(n):
                data=pdf.pages[page].extract_text()
                final=final + "\n" + data

            messagebox.showinfo("Information","PDF is imported")

        else:
            raise Exception("provide pdf file only")
        
    except Exception as e:
        messagebox.showerror("Error","{}".format(e))

    else:
        print("continue to conversion")

brows_pdf = tk.Button(
    card,
    text="📄 Select PDF",
    command=get_pdf,
    bg="#4CAF50",         
    fg="white",
    font=("Helvetica", 11, "bold"),
    relief="solid",      
    borderwidth=2,
    padx=25,
    pady=10,
    activebackground="#ef2c2c",
    activeforeground="white",
    cursor="hand2"
)
brows_pdf.pack(pady=(10, 15))

##conversion store

def convert_audio():
    global final
    global pdf_checker
    
    try:
        print("file information")
        print(pdf_checker)
        export_file_path=filedialog.asksaveasfilename(defaultextension=".mp3")
        final_file=gTTS(text=final,lang="en")
        final_file.save(export_file_path)

        messagebox.showinfo("information","audio file generated")

    except NameError:
        messagebox.showwarning("warning","Import PDF first")

audio_button = tk.Button(
    card,
    text="🔊 Convert to Audio",
    command=convert_audio,
    bg="#3D8DDE",         
    fg="white",
    font=("Helvetica", 12, "bold"),
    relief="solid",
    borderwidth=2,
    padx=22,
    pady=10,
    activebackground="#ff9d1c",
    activeforeground="white",
    cursor="hand2"
)
audio_button.pack(pady=(5, 20))
root.mainloop()

        








