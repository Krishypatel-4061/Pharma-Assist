from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import op1
import mysql.connector as mc
# Global variable to store search type
option_sel = ''

def salehistory():
    window1 = Tk()
    width1 = window1.winfo_screenwidth()
    height1 = window1.winfo_screenheight()
    window1.geometry("%dx%d" % (width1, height1))
    window1.title('SALE-HISTORY')

    # Header
    headlabel = Label(window1, text='SALES HISTORY', font=('TIMES NEW ROMAN', 35, 'bold'), fg='goldenrod', bg='grey10', border=10, relief='groove')
    headlabel.pack(fill=X)

    # Search Frame
    search_frame = Frame(window1, bg='grey10', border=10, relief='groove')
    search_frame.pack(fill=X)
    search_frame.grid_columnconfigure((0,1,2,3,4,5), weight=1)

    Label(search_frame, text='SEARCH BY:', font=('TIMES NEW ROMAN', 20, 'bold'), fg='goldenrod', bg='grey10').grid(row=0, column=0, padx=20, pady=10)

    # Search options
    def update_search_label():
        Label(search_frame, text=f"SELECTED: {option_sel.upper().replace('_', ' ')}", font=('TIMES NEW ROMAN', 12, 'bold'), fg='blue', bg='grey10').grid(row=1, column=0, columnspan=2, pady=5)

    def set_bill():
        global option_sel
        option_sel = 'billno'
        update_search_label()
    
    def set_date():
        global option_sel
        option_sel = 'date_of_purchase'
        update_search_label()

    def set_name():
        global option_sel
        option_sel = 'patient_name'
        update_search_label()

    # Default selection
    global option_sel
    option_sel = 'billno'

    button2 = Frame(search_frame, bg='grey10')
    button2.grid(row=0, column=1, padx=10)

    Button(button2, text='BILL NO', command=set_bill, bg='grey40', fg='goldenrod').pack(side=LEFT, padx=5)
    Button(button2, text='PURCHASE DATE', command=set_date, bg='grey40', fg='goldenrod').pack(side=LEFT, padx=5)
    Button(button2, text='PATIENT NAME', command=set_name, bg='grey40', fg='goldenrod').pack(side=LEFT, padx=5)
    
    # Initial label update
    update_search_label()

    search_var = StringVar()
    Entry(search_frame, textvariable=search_var, font=('TIMES NEW ROMAN', 20), width=20).grid(row=0, column=2, padx=20, pady=10)

    def get_db():
        return mc.connect(host='localhost', user='root', passwd='12345678', database='pharmacy')

    def search1():
        try:
            conn = get_db()
            cursor = conn.cursor()
            
            if option_sel == 'billno':
                query = "select * from bills where billno='{}'".format(search_var.get())
            else:
                query = "select * from bills where {}='{}'".format(option_sel, search_var.get())
            
            cursor.execute(query)
            rows = cursor.fetchall()
            
            for item in history_tree.get_children():
                history_tree.delete(item)
            
            for row in rows:
                history_tree.insert("", "end", values=row)
                
            conn.close()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def showall():
        try:
            conn = get_db()
            cursor = conn.cursor()
            cursor.execute("select * from bills")
            rows = cursor.fetchall()
            
            for item in history_tree.get_children():
                history_tree.delete(item)
            
            for row in rows:
                history_tree.insert("", "end", values=row)
                
            conn.close()
        except Exception as e:
            pass

    def exit1():
        window1.destroy()
        op1.option()

    Button(search_frame, text='SEARCH', command=search1, font=('TIMES NEW ROMAN', 15), bg='grey40').grid(row=0, column=3, padx=10, pady=10)
    Button(search_frame, text='SHOW ALL', command=showall, font=('TIMES NEW ROMAN', 15), bg='grey40').grid(row=0, column=4, padx=10, pady=10)
    Button(search_frame, text='EXIT', command=exit1, font=('TIMES NEW ROMAN', 15), bg='grey40').grid(row=0, column=5, padx=10, pady=10)

    # Results Area
    sale_history_frame = Frame(window1, bg='grey40', border=10, relief='groove')
    sale_history_frame.pack(fill=BOTH, expand=True)
    
    # Treeview
    # Assuming columns based on BILLING.py insert: billno, date, total, patient_name
    # Let's check the insert query in BILLING: "INSERT INTO bills (billno, date_of_purchase, total, patient_name)..."
    columns = ("Bill No", "Date", "Total", "Patient Name")
    history_tree = ttk.Treeview(sale_history_frame, columns=columns, show="headings")
    
    for col in columns:
        history_tree.heading(col, text=col)
        history_tree.column(col, width=150)

    # Scrollbars
    scrollx = Scrollbar(sale_history_frame, orient=HORIZONTAL, command=history_tree.xview)
    scrolly = Scrollbar(sale_history_frame, orient=VERTICAL, command=history_tree.yview)
    history_tree.configure(xscrollcommand=scrollx.set, yscrollcommand=scrolly.set)
    
    scrollx.pack(side=BOTTOM, fill=X)
    scrolly.pack(side=RIGHT, fill=Y)
    history_tree.pack(fill=BOTH, expand=True)

    # Initial Load
    showall()

    window1.mainloop()

if __name__ == "__main__":
    salehistory()