from tkinter import *
from tkinter.filedialog import askopenfilename,asksaveasfilename
root = Tk()
root.title('My Letter Writing Application')
root.geometry('600x400')
root.rowconfigure(0,weight=1)
root.columnconfigure(1,weight=1)
def open_file():
    filepath = askopenfilename(filetypes=[('Text Files','*.txt'),('All Files','*.*')])
    if filepath == '':
        return
    file = open(filepath,'r')
    text = file.read()
    file.close()
    txt_edit.delete(1.0,END)
    txt_edit.insert(END,text)
    root.title('My Letter Writing Application - ' + filepath)
def file_save():
    filepath = asksaveasfilename(defaultextension='.txt',filetypes=[('Text Files','*.txt'),('All Files','*.*')])
    if filepath == '':
            return
    text = txt_edit.get(1.0,END)
    file = open(filepath,'w')
    file.write(text)
    file.close()
    root.title('My Letter Writing Application - ' + filepath)
fr_buttons = Frame(root)
btn_open = Button(fr_buttons,text='Open File',command=open_file)
btn_save = Button(fr_buttons,text='Save File',command=file_save)
btn_open.grid(row=0,column=0,padx=5,pady=5)
btn_save.grid(row=1,column=0,padx=5,pady=5)
fr_buttons.grid(row=0,column=0,sticky='ns')
txt_edit = Text(root)
txt_edit.grid(row=0,column=1,sticky='nsew')
root.mainloop()
