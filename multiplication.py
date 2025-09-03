from tkinter import*
from tkinter.ttk import*
import math

window = Tk()
window.geometry('300x600')
window.title('Multiplication Table')

l0 = Label(window, anchor = 'center')

def generate_table():
    table = ''
    for loop in range(var.get() + 1):
       tables += str(num.get()) + 'X' + str(loop) + '=' + str(num.get() * loop) + '\n'
    l0.configure(text = tables)
    l0.grid(row = 5, column = 1)

l1 = Label(window, text = 'Multiplication Table')
l1.grid(row = 0, column = 0, columnspan = 3, pady = 25)

num = IntVar()
c1 = Combobox(window, textvariable = num, width = 5)
c1['values'] = tuple(range(101))
c1.grid(row = 1, column = 1)

l2 = Label(window, text = 'Number and Range')
l2.grid(row = 1, column = 0)

var = IntVar()
r1 = Radiobutton(window, text = '10', variable = var, value = 10)
r2 = Radiobutton(window, text = '20', variable = var, value = 10)
r3 = Radiobutton(window, text = '30', variable = var, value = 10)
var.set(10)
r1.grid(row = 1, column = 2)
r2.grid(row = 2, column = 2, padx = 30)
r3.grid(row = 3, column = 2, padx = 30)

b1 = Button(window, text = 'Generate', command = generate_table)
b1.grid(row = 4, column = 1)


window.mainloop()