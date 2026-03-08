from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import op1
import mysql.connector as mc


def stockupdate():
    window1 = Tk()
    width1 = window1.winfo_screenwidth()
    height1 = window1.winfo_screenheight()
    window1.geometry("%dx%d" % (width1, height1))
    window1.title('STOCK-UPDATE')
    # window1.iconbitmap('update.ico')

    # Header
    headlabel = Label(window1, text='STOCK UPDATE', font=('TIMES NEW ROMAN', 35, 'bold'), fg='grey15', bg='dark turquoise', border=10, relief='groove')
    headlabel.pack(fill=X)

    # Main Container
    main_frame = Frame(window1, bg='POWDER BLUE')
    main_frame.pack(fill=BOTH, expand=True)
    main_frame.grid_columnconfigure(0, weight=1) # Left side
    main_frame.grid_columnconfigure(1, weight=2) # Right side (Data Display)
    main_frame.grid_rowconfigure(0, weight=1)

    # Left Side: Update Details Form
    update_frame = LabelFrame(main_frame, text='UPDATE DETAILS', font=('TIMES NEW ROMAN', 30, 'bold'), fg='cyan4', bg='POWDER BLUE', border=10, relief='groove')
    update_frame.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
    
    # Configure grid for inputs
    update_frame.grid_columnconfigure(1, weight=1)

    # Variables
    mname_var = StringVar()
    mcode_var = IntVar()
    quantity_var = IntVar()
    price_var = IntVar()
    pdate_var = StringVar()
    mdate_var = StringVar()
    edate_var = StringVar()
    batno_var = IntVar()
    acode_var = IntVar()

    # Input Fields
    # (Simplified Helper Function to create labels/entries)
    def create_input(label_text, var, row):
        Label(update_frame, text=label_text, font=('TIMES NEW ROMAN', 18, 'bold'), fg='white', bg='medium turquoise').grid(row=row, column=0, padx=10, pady=5, sticky='w')
        Entry(update_frame, textvariable=var, font=('TIMES NEW ROMAN', 18, 'bold'), bd=5).grid(row=row, column=1, padx=10, pady=5, sticky='ew')

    create_input('MEDICINE NAME', mname_var, 0)
    create_input('MEDICINE CODE', mcode_var, 1)
    create_input('QUANTITY', quantity_var, 2)
    create_input('MRP (per item)', price_var, 3)
    create_input('PURCHASE DATE (YYYY-MM-DD)', pdate_var, 4)
    create_input('MANUFACTURE DATE', mdate_var, 5)
    create_input('EXPIRY DATE', edate_var, 6)
    create_input('BATCH NO.', batno_var, 7)
    create_input('AGENT CODE', acode_var, 8)

    # Database Functions
    def get_db():
        return mc.connect(host='localhost', user='root', passwd='12345678', database='pharmacy')

    def display_data():
        try:
            conn = get_db()
            q = 'select * from stock'
            cursor = conn.cursor()
            cursor.execute(q)
            rows = cursor.fetchall()
            
            # Clear existing data
            for item in stock_tree.get_children():
                stock_tree.delete(item)
            
            # Insert new data
            for row in rows:
                stock_tree.insert("", "end", values=row)
                
            conn.close()
        except Exception as e:
            pass # Suppress initial load error

    def add():
        try:
            conn = get_db()
            cursor = conn.cursor()
            
            # Auto-increment logic
            cursor.execute("select count(*) from stock")
            res = cursor.fetchall()
            sno = res[0][0] + 1
            
            query = "INSERT INTO stock (sr_no, med_code, med_name, mrp, avail_stock, batch_no, manufacture_date, exp_date, purchase_date, agentcode) VALUES ({},{}, '{}', {},{}, '{}', '{}', '{}', '{}', {})".format(
                sno, mcode_var.get(), mname_var.get(), int(price_var.get()), quantity_var.get(), batno_var.get(), mdate_var.get(), edate_var.get(), pdate_var.get(), acode_var.get()
            )
            cursor.execute(query)
            conn.commit()
            conn.close()
            display_data()
            clear()
            messagebox.showinfo("Success", "Stock Added Successfully")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def update():
        try:
            conn = get_db()
            cursor = conn.cursor()
            query = "update stock set med_name='{}', mrp={}, avail_stock={}, manufacture_date='{}', exp_date='{}', purchase_date='{}', agentcode={} where med_code='{}' and batch_no='{}'".format(
                mname_var.get(), float(price_var.get()), quantity_var.get(), mdate_var.get(), edate_var.get(), pdate_var.get(), acode_var.get(), mcode_var.get(), batno_var.get()
            )
            cursor.execute(query)
            conn.commit()
            conn.close()
            display_data()
            messagebox.showinfo("Success", "Stock Updated Successfully")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def clear():
        mcode_var.set(0)
        mname_var.set('')
        price_var.set(0)
        quantity_var.set(0)
        batno_var.set(0)
        mdate_var.set('')
        edate_var.set('')
        pdate_var.set('')
        acode_var.set(0)

    def exit1():
        window1.destroy()
        op1.option()

    # Buttons
    button_frame = LabelFrame(window1, fg='white', bg='CADET BLUE', border=10, relief='groove')
    button_frame.pack(fill=X)
    button_frame.grid_columnconfigure((0,1,2,3), weight=1)

    Button(button_frame, text='ADD', font=('TIMES NEW ROMAN', 23, 'bold'), command=add).grid(row=0, column=0, padx=20, pady=10)
    Button(button_frame, text='UPDATE', font=('TIMES NEW ROMAN', 23, 'bold'), command=update).grid(row=0, column=1, padx=20, pady=10)
    Button(button_frame, text='CLEAR', font=('TIMES NEW ROMAN', 23, 'bold'), command=clear).grid(row=0, column=2, padx=20, pady=10)
    Button(button_frame, text='EXIT', font=('TIMES NEW ROMAN', 23, 'bold'), command=exit1).grid(row=0, column=3, padx=20, pady=10)

    # Right Side: Data Display Area
    stock_frame = Frame(main_frame, bg='grey40', border=5, relief='groove')
    stock_frame.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")
    
    Label(stock_frame, text='STOCK ENTRY', font=('TIMES NEW ROMAN', 20, 'bold'), bg='grey40', fg='white').pack(fill=X)
    
    # Treeview
    columns = ("Sr No", "Code", "Name", "MRP", "Stock", "Batch", "Mfg Date", "Exp Date", "Pur Date", "Agent")
    stock_tree = ttk.Treeview(stock_frame, columns=columns, show="headings")
    
    for col in columns:
        stock_tree.heading(col, text=col)
        stock_tree.column(col, width=80) # Adjust width as needed

    # Scrollbars
    scrollx = Scrollbar(stock_frame, orient=HORIZONTAL, command=stock_tree.xview)
    scrolly = Scrollbar(stock_frame, orient=VERTICAL, command=stock_tree.yview)
    stock_tree.configure(xscrollcommand=scrollx.set, yscrollcommand=scrolly.set)
    
    scrollx.pack(side=BOTTOM, fill=X)
    scrolly.pack(side=RIGHT, fill=Y)
    stock_tree.pack(fill=BOTH, expand=True)

    # Initial Load
    display_data()

    window1.mainloop()

if __name__ == "__main__":
    stockupdate()