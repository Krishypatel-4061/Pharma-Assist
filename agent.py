from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import op1
import mysql.connector as mc


def agentdetial():
    window1 = Tk()
    width1 = window1.winfo_screenwidth()
    height1 = window1.winfo_screenheight()
    window1.geometry("%dx%d" % (width1, height1))
    window1.title('AGENT-DETAILS')

    # Header
    headlabel = Label(window1, text='AGENT DETAIL', font=('TIMES NEW ROMAN', 35, 'bold'), fg='white', bg='forest green', border=10, relief='groove')
    headlabel.pack(fill=X)

    # Main Container
    main_frame = Frame(window1, bg='springgreen4')
    main_frame.pack(fill=BOTH, expand=True)
    main_frame.grid_columnconfigure(0, weight=1) # Left side
    main_frame.grid_columnconfigure(1, weight=2) # Right side (Data Display)
    main_frame.grid_rowconfigure(0, weight=1)

    # Left Side: Agent Details Form
    agent_detail_frame = LabelFrame(main_frame, text='AGENT DETAILS', font=('TIMES NEW ROMAN', 30, 'bold'), fg='palegreen3', bg='springgreen4', border=10, relief='groove')
    agent_detail_frame.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
    
    # Configure grid for inputs
    agent_detail_frame.grid_columnconfigure(1, weight=1)

    # Variables
    aname_var = StringVar()
    acode_var = IntVar()
    phno_var = IntVar()
    address_var = StringVar()
    bill_var = IntVar()

    def create_input(label_text, var, row):
        Label(agent_detail_frame, text=label_text, font=('TIMES NEW ROMAN', 20, 'bold'), fg='white', bg='springgreen3').grid(row=row, column=0, padx=10, pady=10, sticky='w')
        Entry(agent_detail_frame, textvariable=var, font=('TIMES NEW ROMAN', 20, 'bold'), width=20, bd=5).grid(row=row, column=1, padx=10, pady=10, sticky='ew')

    create_input('AGENT NAME', aname_var, 0)
    create_input('AGENT CODE', acode_var, 1)
    create_input('PHONE NO.', phno_var, 2)
    create_input('ADDRESS', address_var, 3)
    create_input('BILLS LEFT TO PAY', bill_var, 4)

    # ID Type Combobox
    Label(agent_detail_frame, text='ID TYPE', font=('TIMES NEW ROMAN', 20, 'bold'), fg='white', bg='springgreen3').grid(row=5, column=0, padx=10, pady=10, sticky='w')
    id_type_box = ttk.Combobox(agent_detail_frame, font=('TIMES NEW ROMAN', 20, 'bold'), width=19)
    id_type_box['values'] = ('AADHAAR CARD', 'DRIVING LICENSE', 'PAN CARD', 'VOTER CARD')
    id_type_box.current(0)
    id_type_box.grid(row=5, column=1, padx=10, pady=10, sticky='ew')

    def get_db():
        return mc.connect(host='localhost', user='root', passwd='12345678', database='pharmacy')

    def refresh_grid():
        try:
            conn = get_db()
            cursor = conn.cursor()
            cursor.execute("select * from agent")
            rows = cursor.fetchall()
            
            # Clear existing data
            for item in agent_tree.get_children():
                agent_tree.delete(item)
            
            # Insert new data
            for row in rows:
                agent_tree.insert("", "end", values=row)
                
            conn.close()
        except Exception as e:
            pass

    def add():
        try:
            conn = get_db()
            cursor = conn.cursor()
            query = "INSERT INTO agent (agentcode, agentname, phoneno, address, pending_bill) VALUES ({},'{}',{},'{}',{})".format(
                acode_var.get(), aname_var.get(), phno_var.get(), address_var.get(), bill_var.get()
            )
            cursor.execute(query)
            conn.commit()
            conn.close()
            refresh_grid()
            messagebox.showinfo("Success", "Agent Added Successfully")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def search():
        try:
            conn = get_db()
            cursor = conn.cursor()
            query = "select * from agent where agentname='{}' or agentcode={}".format(aname_var.get(), acode_var.get())
            cursor.execute(query)
            rows = cursor.fetchall()
            
            for item in agent_tree.get_children():
                agent_tree.delete(item)
            
            for row in rows:
                agent_tree.insert("", "end", values=row)
                
            conn.close()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def update():
        try:
            conn = get_db()
            cursor = conn.cursor()
            query = "update agent set phoneno={}, address='{}', pending_bill={} where agentcode={} or agentname='{}'".format(
                phno_var.get(), address_var.get(), bill_var.get(), acode_var.get(), aname_var.get()
            )
            cursor.execute(query)
            conn.commit()
            conn.close()
            refresh_grid()
            messagebox.showinfo("Success", "Agent Updated Successfully")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def clear():
        acode_var.set(0)
        aname_var.set('')
        phno_var.set(0)
        address_var.set('')
        bill_var.set(0)
        refresh_grid()

    def exit1():
        window1.destroy()
        op1.option()

    # Buttons
    button_frame = LabelFrame(window1, fg='white', bg='palegreen3', border=10, relief='groove')
    button_frame.pack(fill=X)
    button_frame.grid_columnconfigure((0,1,2,3,4), weight=1)
    
    Button(button_frame, text='ADD', font=('TIMES NEW ROMAN', 23, 'bold'), command=add).grid(row=0, column=0, padx=20, pady=10)
    Button(button_frame, text='SEARCH', font=('TIMES NEW ROMAN', 23, 'bold'), command=search).grid(row=0, column=1, padx=20, pady=10)
    Button(button_frame, text='UPDATE', font=('TIMES NEW ROMAN', 23, 'bold'), command=update).grid(row=0, column=2, padx=20, pady=10)
    Button(button_frame, text='CLEAR', font=('TIMES NEW ROMAN', 23, 'bold'), command=clear).grid(row=0, column=3, padx=20, pady=10)
    Button(button_frame, text='EXIT', font=('TIMES NEW ROMAN', 23, 'bold'), command=exit1).grid(row=0, column=4, padx=20, pady=10)

    # Right Side: Data Display Area
    stock_frame = Frame(main_frame, bg='grey40', border=5, relief='groove')
    stock_frame.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")
    
    Label(stock_frame, text='AGENT DETAIL', font=('TIMES NEW ROMAN', 20, 'bold'), bg='grey40', fg='white').pack(fill=X)
    
    # Treeview
    columns = ("Code", "Name", "Phone", "Address", "Pending Bill")
    agent_tree = ttk.Treeview(stock_frame, columns=columns, show="headings")
    
    for col in columns:
        agent_tree.heading(col, text=col)
        agent_tree.column(col, width=100)

    # Scrollbars
    scrollx = Scrollbar(stock_frame, orient=HORIZONTAL, command=agent_tree.xview)
    scrolly = Scrollbar(stock_frame, orient=VERTICAL, command=agent_tree.yview)
    agent_tree.configure(xscrollcommand=scrollx.set, yscrollcommand=scrolly.set)
    
    scrollx.pack(side=BOTTOM, fill=X)
    scrolly.pack(side=RIGHT, fill=Y)
    agent_tree.pack(fill=BOTH, expand=True)
    
    refresh_grid()
    window1.mainloop()

if __name__ == "__main__":
    agentdetial()