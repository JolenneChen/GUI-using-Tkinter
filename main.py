import tkinter as tk

def get_name():
    value = name.get()
    output.config(text = "Hello "+ value)
window = tk.Tk()
window.geometry("400x400")
window['bg'] = 'lightblue'
window.title("Hello")
main_frame = tk.Frame(window)
main_frame.pack(anchor="center",pady=40)


text = tk.Label(main_frame,text = "Jolenne",fg = "red", bg ='white',font =("Helventica",16))
text.pack(pady=20)
frame = tk.Frame(main_frame,bg="gold")
frame.pack(padx= 10)
# text.grid()
# text.place(x = 100, y = 100)
name_label = tk.Label(frame, text="Name : ",fg="black", bg="white", font=("Ariel",10))
name_label.pack(pady=30, padx=10, side="left")
name = tk.Entry(frame,fg ="white",bg="blue",font = ("Aries",12), width="20")
name.pack(pady=30, side="right",padx=10)
button = tk.Button(main_frame,text = "Submit",fg = "white",bg ="green",width=15,command=get_name, font =("Helventica",15))
button.pack(pady=10)
output = tk.Label(main_frame,text ="",fg = "black",font =("Helventica",15))
output.pack(pady=10)

window.mainloop()
