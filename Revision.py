from tkinter import *
root = Tk()
root.title('Text Editor')
root.geometry('500x400')
sentence_lbl = Label(root,text='Enter any sentence')
sentence_lbl.pack()
sentence_entry = Entry(root)
sentence_entry.pack()
def display():
    sentence = sentence_entry.get()
    final_output = 'Your sentence was: ' + str(sentence) + '\n'
    text_box.insert(END,final_output)
def clear():
    text_box.delete(1.0,END)
text_box = Text(root,width=34,height=4)
text_box.pack()
btn_add = Button(root,text='Show Text',command=display,bg='green')
btn_add.pack()
btn_clear = Button(root,text='Clear Text',command=clear,bg='green')
btn_clear.pack()
root.mainloop()