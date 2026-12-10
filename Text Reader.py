from tkinter import *
root = Tk()
root.title('Read Only')
root.geometry('500x400')
def file_open():
    file = open('text reader.txt','r')
    content = file.read() + '\n'
    text_box.insert(END,content)
    file.close()
text_box = Text(root,width=40,height=10)
text_box.pack()
btn = Button(root,text='Show Text',command=file_open)
btn.pack()
root.mainloop()