import tkinter as tk
inventory = []
main = tk.Tk()
main.title("Påsen")
main.rowconfigure([0,1,2], minsize = 50)
main.columnconfigure([0,1,2], minsize = 100)
text_box = tk.Text(main, height = 10)
text_box.grid(row = 0, columnspan = 3, padx=5, pady = 5)
input_label = tk.Label(main, text = "Lägg till i påsen: ")
input_label.grid(row = 1, column = 0)
input_text = tk.Entry(main)
input_text.grid(row = 1, column = 1)
def add_to_bag(event = None):
    if input_text.get() == "":
        text_box.insert(tk.END, "Du kan inte lägga till tomt i påsen.\n")
        return
    inventory.append(input_text.get())
    text_box.insert(tk.END, input_text.get() + " har lagts till i påsen.\n")
    input_text.delete(0, tk.END)
def show_bag(event = None):
    text_box.delete(1.0, tk.END)
    if not inventory:
        text_box.insert(tk.END, "Påsen är tom.\n")
        return
    else:
        text_box.insert(tk.END, "I påsen hittar du:\n")
        text_box.insert(tk.END, "\n".join(inventory) + "\n")
def delete_from_bag(event = None):
    if input_text.get()=="":
        text_box.insert(tk.END, "det finns inte alls i påsen, ta bort något som finns elelr spara något först.\n")
        return
    inventory.append(input_text.get())
    text_box.delete(tk.END, input_text.get() + " har tagits bort från påsen.\n")
    input_text.delete(2.0, tk.END)


add_button = tk.Button(main, text = "ta bort från påsen", command=delete_from_bag)
add_button.grid(row = 3, column = 2)

add_button = tk.Button(main, text = "Spara i påsen", command=add_to_bag)
add_button.grid(row = 1, column = 2)
show_button = tk.Button(main, text = "Visa innehållet i påsen", command=show_bag)
show_button.grid(row = 2, column = 0)
quit_button = tk.Button(main, text = "Avsluta", command=quit)
quit_button.grid(row = 2, column = 2)


main.mainloop()