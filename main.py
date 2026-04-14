import ctypes
ctypes.windll.user32.SetProcessDPIAware()
import sqlite3
con = sqlite3.connect('database.db')
cur = con.cursor()

import tkinter as tk
from tkinter import messagebox
from tkinter.ttk import Treeview
from tkinter.ttk import Combobox
from datetime import datetime 

window = tk.Tk()
window.title('applicationMk1')
window.geometry('640x720')
window.minsize(640,480)
window.option_add('*font','Calibri  20')

strvar = tk.StringVar(value=' ')

#------------fm1-------------------------
balance_var = tk.StringVar(value='0')
spent_var = tk.StringVar(value='0')

fm1 = tk.LabelFrame(window,text='status',font=('Calibri', 30))
fm1.grid(row=0,padx=20)
tk.Label(fm1,text='Balance:').grid(row=0,column=0,padx=5, sticky=tk.E)
tk.Label(fm1,textvariable=balance_var).grid(row=0,column=1, sticky=tk.W)
tk.Label(fm1,text='this month total spent:').grid(row=1,column=0,padx=5, sticky=tk.E)
tk.Label(fm1,textvariable=spent_var).grid(row=1,column=1, sticky=tk.W)


#------------fm2-------------------------
fm2 = tk.LabelFrame(window,text='status',font=('Calibri', 30))
fm2.grid(row=1,padx=5, ipadx=84)
radio1 = tk.Radiobutton(fm2, text='receive', variable=strvar,value='receive')
radio1.grid(row=1, column=0, padx=10)
radio2 = tk.Radiobutton(fm2, text='spent', variable=strvar,value='spent')
radio2.grid(row=1, column=1, padx=10)

tk.Label(fm2,text='amount:').grid(row=2, column=0, padx=10, pady=10,sticky=tk.E)
en1 = tk.Entry(fm2, width=10)
en1.grid(row=2, column=1,padx=10)

tk.Label(fm2,text='note:').grid(row=3, column=0, padx=10, pady=10,sticky=tk.E)

item = ['food','drink','cloth','etc']
combo = Combobox(fm2, values=item,width=9)
combo.current(0)
combo.grid(row=3, column=1, padx=10, pady=10)
#-----------------------------------------------

save_btn = tk.Button(window,text='SAVE',command=lambda:btn_click(save_btn))
save_btn.grid(row=3, columnspan=2, padx=80, pady=10, sticky=tk.W)


def btn_click(button):
    state = strvar.get()
    note = combo.get()

    try:
        amount = int(en1.get())
    except:
        messagebox.showerror("Error","Invalid amount")
        return

    sql2 = 'INSERT INTO sheet1 VALUES(?,?,?)'
    r = cur.execute(sql2 ,[state,amount,note])
    con.commit()
    text = button.cget('text')
    messagebox.showinfo(message=text + ' COMPLETED')

    en1.delete(0, tk.END)
    combo.current(0)
    strvar.set(value=' ')

    load_data()

def load_data():    
    # Get fresh data from database
    cur.execute("SELECT SUM(CASE WHEN state='receive' THEN amount ELSE 0 END) - " \
    "SUM(CASE WHEN state='spent' THEN amount ELSE 0 END) " \
    "AS balance FROM sheet1")
    result = cur.fetchone()[0]
    if result is None:
        result = 0
    balance_var.set(result)
    cur.execute("SELECT SUM(CASE WHEN state='spent' THEN amount ELSE 0 END) " \
    "FROM sheet1")
    spent = cur.fetchone()[0]
    if spent is None:
        spent = 0
    spent_var.set(spent)

load_data()
window.mainloop()