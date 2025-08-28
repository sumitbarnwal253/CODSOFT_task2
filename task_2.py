from tkinter import *
window=Tk()
window.geometry('312x324')
window.resizable(0,0)
window.title('CALCULATOR')
def btn_click(item):
    global expression
    expression+=str(item)
    input_text.set(expression)
def btn_clear():
    global expression
    expression=''
    input_text.set('')
def btn_equal():
    global expression
    try:
        result=str(eval(expression))
    except SyntaxError:
        result='Invalid expression!'
    input_text.set(result)
    expression=''
expression=''
input_text=StringVar()
input_frame=Frame(window, width=312, height=50, highlightbackground='black', highlightcolor='black')
input_frame.pack(side=TOP)
input_field=Entry(input_frame,textvariable=input_text, font=('arial', 18), width=50, bg='lightgray')
input_field.grid(row=0, column=0, ipadx=8, ipady=10, columnspan=4)
btns_frame=Frame(window, width=312, height=272.5, bg='gray')
btns_frame.pack()

# first row
clear=Button(btns_frame, text='C', fg='black', width=32, height=3, bd=0, bg='pink', cursor='hand2', command=btn_clear).grid(row=0, column=0, columnspan=3, sticky="nsew")
divide=Button(btns_frame, text='/', fg='black', width=10, height=3, bg='white', cursor='hand2', command=lambda: btn_click('/')).grid(row=0, column=3)

# second row
seven=Button(btns_frame, text='7', fg='black', width=10, height=3, bg='white', cursor='hand2', command=lambda: btn_click(7)).grid(row=1, column=0)
eight=Button(btns_frame, text='8', fg='black', width=10, height=3, bg='white', cursor='hand2', command=lambda: btn_click(8)).grid(row=1, column=1)
nine=Button(btns_frame, text='9', fg='black', width=10, height=3, bg='white', cursor='hand2', command=lambda: btn_click(9)).grid(row=1, column=2)
multiply=Button(btns_frame, text='*', fg='black', width=10, height=3, bg='white', cursor='hand2', command=lambda: btn_click('*')).grid(row=1, column=3)

# third row
four=Button(btns_frame, text='4', fg='black', width=10, height=3, bg='white', cursor='hand2', command=lambda: btn_click(4)).grid(row=2, column=0)
five=Button(btns_frame, text='5', fg='black', width=10, height=3, bg='white', cursor='hand2', command=lambda: btn_click(5)).grid(row=2, column=1)
six=Button(btns_frame, text='6', fg='black', width=10, height=3, bg='white', cursor='hand2', command=lambda: btn_click(6)).grid(row=2, column=2)
subtract=Button(btns_frame, text='-', fg='black', width=10, height=3, bg='white', cursor='hand2', command=lambda: btn_click('-')).grid(row=2, column=3)

# fourth row
one=Button(btns_frame, text='1', fg='black', width=10, height=3, bg='white', cursor='hand2', command=lambda: btn_click(1)).grid(row=3, column=0)
two=Button(btns_frame, text='2', fg='black', width=10, height=3, bg='white', cursor='hand2', command=lambda: btn_click(2)).grid(row=3, column=1)
three=Button(btns_frame, text='3', fg='black', width=10, height=3, bg='white', cursor='hand2', command=lambda: btn_click(3)).grid(row=3, column=2)
add=Button(btns_frame, text='+', fg='black', width=10, height=3, bg='white', cursor='hand2', command=lambda: btn_click('+')).grid(row=3, column=3)

# fifth row
zero=Button(btns_frame, text='0', fg='black', width=20, height=3, bg='white', cursor='hand2', command=lambda: btn_click(0)).grid(row=4, column=0, columnspan=2, sticky="nsew")
point=Button(btns_frame, text='.', fg='black', width=10, height=3, bg='white', cursor='hand2', command=lambda: btn_click('.')).grid(row=4, column=2)
equals=Button(btns_frame, text='=', fg='black', width=10, height=3, bg='turquoise', cursor='hand2', command=btn_equal).grid(row=4, column=3)

window.mainloop()