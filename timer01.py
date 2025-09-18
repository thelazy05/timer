from tkinter import *
from tkinter import messagebox
#==Props=================================================================================================================
mainwin = Tk()
mainwin.geometry('600x290+300+150')
mainwin.title('Timer')
mainwin.resizable(0,0)
mainwin.config(bg= "#412473")
mainwin.iconbitmap()
#==Functions=============================================================================================================
timer = 0
#__Set______________________________________________________________________________________________________________
def set():
    global timer
    timer = int(ent_time.get())
#__Start____________________________________________________________________________________________________________
def start():
    global timer
    if timer >= 0:
        btn_set.config(state= DISABLED)
        btn_start.config(state= DISABLED)
        lbl_timer.config(text= timer)
        timer -= 1
        lbl_timer.after(1000,start)

        if timer < 0:
            ent_time.delete(0,END)
            messagebox.showinfo('Countdown',"Your Time's Up!")
            btn_set.config(state= NORMAL)
            btn_start.config(state= NORMAL)    
#__Reset____________________________________________________________________________________________________________
def reset():
    global timer
    reset = messagebox.askyesno('RESET','Do You Want To Reset The Time?')
    if reset:
        timer = 0
        ent_time.delete(0,END)
        lbl_timer.config(text= '')
        btn_set.config(state= NORMAL)
        btn_start.config(state= NORMAL)
#==Widgets===============================================================================================================
# ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ ↓ 
#==Labels================================================================================================================
lbl_info = Label(text= "Enter the Time ",font= ('Century',20,'bold'),bg= "#412473",fg= '#FFFFFF')
lbl_info.place(x= 60,y= 95)

lbl_guide = Label(text= "In Seconds*",font= ('Monotype Corsiva',12,'bold','italic'),bg= "#412473",fg= '#FF8FFF')
lbl_guide.place(x= 130,y= 127)

lbl_guide2 = Label(text= f"Please set the time first\n then click start to countdown !",font= ('Monotype Corsiva',12,'bold','underline')
                   ,bg= "#412473",fg= '#FF8FFF')
lbl_guide2.place(x= 315,y= 50)

lbl_timer = Label(text= '',font= ('MRT_Moharram Bold',40,'bold'),bg= "#412473",fg= '#FF8FFF')
lbl_timer.place(x=140,y= 35)
#==Entries===============================================================================================================
timee = StringVar()

ent_time = Entry(mainwin,textvariable=  timee,font= ('MRT_Moharram Bold',18,'bold'),fg="#FF8FFF",bg= "#000000",relief= SOLID)
ent_time.place(x= 295,y= 98,width= 265,height= 35)
ent_time.focus()
#==Buttons===============================================================================================================
btn_set = Button(text= 'Set',font= ('MRT_Moharram Bold',22,'bold'),bg= "#FF8FFF",fg= '#FFFFFF',command= set)
btn_set.place(x= 60,y= 200,width= 150,height= 70)

btn_start = Button(text= 'Start',font= ('MRT_Moharram Bold',22,'bold'),bg= "#FF8FFF",fg= '#FFFFFF',command= start)
btn_start.place(x= 235,y= 200,width= 150,height= 70)

btn_reset = Button(text= 'Reset',font= ('MRT_Moharram Bold',22,'bold'),bg= "#FF8FFF",fg= '#FFFFFF',command= reset)
btn_reset.place(x= 410,y= 200,width= 150,height= 70)
#==TheEnd================================================================================================================
mainwin.mainloop()