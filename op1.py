from tkinter import *
from tkinter import ttk
# Import other modules (Must exist in same folder)
import BILLING
import STOCKUPDATE
import agent
import history
import login # To go back to login if needed

def option():
    window = Tk()
    width1 = window.winfo_screenwidth()
    height1 = window.winfo_screenheight()
    window.geometry("%dx%d" % (width1, height1))
    window.title('OPTION-TAB')

    # Main Canvas for Background
    canvas1 = Canvas(window, width=width1, height=height1, bg='lightskyblue')
    canvas1.pack(fill="both", expand=True)

    try:
        bg = PhotoImage(file="pharma bg 2.png")
        canvas1.create_image(0, 0, image=bg, anchor="nw")
    except:
        pass

    # Header
    # Using a Label directly on canvas or packing it at the top
    headlabel = Label(window, text='OPTIONS', font=('TIMES NEW ROMAN', 35, 'bold'), fg='white', bg='lightskyblue', border=10, relief='groove')
    headlabel.place(relx=0.5, rely=0.1, anchor=CENTER, relwidth=1.0)

    # Navigation Functions
    def bill():
        window.destroy()
        BILLING.billing()

    def stock():
        window.destroy()
        STOCKUPDATE.stockupdate()

    def agent1():
        window.destroy()
        agent.agentdetial()

    def sale():
        window.destroy()
        history.salehistory()

    def exite():
        window.destroy()
        # login.login() # Optional: go back to login

    # Button Frame - Centered
    btn_frame = Frame(window, bg='lightskyblue', bd=0)
    btn_frame.place(relx=0.5, rely=0.5, anchor=CENTER)

    # Configure grid weights for responsiveness within the frame
    btn_frame.grid_columnconfigure(0, weight=1)
    btn_frame.grid_columnconfigure(1, weight=1)
    
    # Buttons with Grid Layout
    # Using 'sticky="ew"' to make them expand evenly if needed, and padding for spacing
    
    Button(btn_frame, text='BILLING', font=('TIMES NEW ROMAN', 20, 'bold'), bd=5, relief='groove', command=bill, width=20).grid(row=0, column=0, padx=20, pady=20)
    
    Button(btn_frame, text='STOCK UPDATE', font=('TIMES NEW ROMAN', 20, 'bold'), bd=5, relief='groove', command=stock, width=20).grid(row=0, column=1, padx=20, pady=20)
    
    Button(btn_frame, text='AGENT DETAIL', font=('TIMES NEW ROMAN', 20, 'bold'), bd=5, relief='groove', command=agent1, width=20).grid(row=1, column=0, padx=20, pady=20)
    
    Button(btn_frame, text='SALES HISTORY', font=('TIMES NEW ROMAN', 20, 'bold'), bd=5, relief='groove', command=sale, width=20).grid(row=1, column=1, padx=20, pady=20)
    
    Button(btn_frame, text='EXIT', font=('TIMES NEW ROMAN', 20, 'bold'), bd=5, relief='groove', command=exite, width=20, bg='red').grid(row=2, column=0, columnspan=2, padx=20, pady=20)

    window.mainloop()

if __name__ == "__main__":
    option()