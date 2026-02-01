import tkinter as tk

def get_name():
    value = name.get()
    output.config(text = "Hello "+ value)
window = tk.Tk()
window.geometry("400x400")
window['bg'] = 'lightblue'
window.title("Hello")
text = tk.Label(window,text = "Jolenne",fg = "red", bg ='white',font =("Helventica",16))
text.pack()
# text.grid()
# text.place(x = 100, y = 100)
name = tk.Entry(window,fg ="white",bg="blue",font = ("Aries",12), width="20")
name.pack()
button = tk.Button(window,text = "Submit",fg = "white",bg ="green",width=15,command=get_name, font =("Helventica",15))
button.pack()
output = tk.Label(window,text ="",fg = "black",font =("Helventica",15))
output.pack()

window.mainloop()



