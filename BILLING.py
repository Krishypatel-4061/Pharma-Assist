from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import op1
import csv
import mysql.connector as mc
import os

total_amount = 0.0

def billing():
    window1 = Tk()
    width1 = window1.winfo_screenwidth()
    height1 = window1.winfo_screenheight()
    window1.geometry("%dx%d" % (width1, height1))
    window1.title('BILL-AREA')

    # Header
    headlabel = Label(window1, text='BILLING AREA', font=('TIMES NEW ROMAN', 35, 'bold'), fg='blue4', bg='dodger blue', border=10, relief='groove')
    headlabel.pack(fill=X)

    # Main Container for responsive layout
    main_frame = Frame(window1)
    main_frame.pack(fill=BOTH, expand=True)
    main_frame.grid_columnconfigure(0, weight=1) # Left side
    main_frame.grid_columnconfigure(1, weight=1) # Right side
    main_frame.grid_rowconfigure(0, weight=1)

    # Left Side: Inputs
    left_frame = Frame(main_frame)
    left_frame.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
    left_frame.grid_columnconfigure(0, weight=1)

    # Patient Info Frame
    patientinfo_frame = LabelFrame(left_frame, text='PATIENT INFO', font=('TIMES NEW ROMAN', 20, 'bold'), bg='deepskyblue3', fg='blue3', border=10, relief='groove')
    patientinfo_frame.pack(fill=X, pady=(0, 10))
    
    # Configure grid for patient info
    patientinfo_frame.grid_columnconfigure((1, 3, 5), weight=1)

    # Variables
    pname_var = StringVar()
    billno_var = IntVar()
    pdate_var = StringVar()
    
    mname_var = StringVar()
    batno_var = IntVar()
    quantity_var = IntVar()

    # Patient Inputs
    Label(patientinfo_frame, text='PATIENT NAME', bg='deepskyblue3', fg='white', font=('TIMES NEW ROMAN', 12, 'bold')).grid(row=0, column=0, padx=5, pady=10, sticky='w')
    Entry(patientinfo_frame, textvariable=pname_var).grid(row=0, column=1, padx=5, pady=10, sticky='ew')

    Label(patientinfo_frame, text='BILL NO', bg='deepskyblue3', fg='white', font=('TIMES NEW ROMAN', 12, 'bold')).grid(row=0, column=2, padx=5, pady=10, sticky='w')
    Entry(patientinfo_frame, textvariable=billno_var).grid(row=0, column=3, padx=5, pady=10, sticky='ew')

    Label(patientinfo_frame, text='DATE', bg='deepskyblue3', fg='white', font=('TIMES NEW ROMAN', 12, 'bold')).grid(row=0, column=4, padx=5, pady=10, sticky='w')
    Entry(patientinfo_frame, textvariable=pdate_var).grid(row=0, column=5, padx=5, pady=10, sticky='ew')

    # Medicine Info Frame
    medicineinfo_frame = LabelFrame(left_frame, text='MEDICINE INFO', font=('TIMES NEW ROMAN', 20), bg='steelblue1', border=10)
    medicineinfo_frame.pack(fill=X, pady=10)
    medicineinfo_frame.grid_columnconfigure(1, weight=1)

    Label(medicineinfo_frame, text='MEDICINE NAME', bg='steelblue1', font=('TIMES NEW ROMAN', 12, 'bold')).grid(row=0, column=0, padx=10, pady=10, sticky='w')
    Entry(medicineinfo_frame, textvariable=mname_var).grid(row=0, column=1, padx=10, pady=10, sticky='ew')

    Label(medicineinfo_frame, text='BATCH NO', bg='steelblue1', font=('TIMES NEW ROMAN', 12, 'bold')).grid(row=1, column=0, padx=10, pady=10, sticky='w')
    Entry(medicineinfo_frame, textvariable=batno_var).grid(row=1, column=1, padx=10, pady=10, sticky='ew')

    Label(medicineinfo_frame, text='QUANTITY', bg='steelblue1', font=('TIMES NEW ROMAN', 12, 'bold')).grid(row=2, column=0, padx=10, pady=10, sticky='w')
    Entry(medicineinfo_frame, textvariable=quantity_var).grid(row=2, column=1, padx=10, pady=10, sticky='ew')

    # Buttons for Medicine
    btn_frame_med = Frame(medicineinfo_frame, bg='steelblue1')
    btn_frame_med.grid(row=3, column=0, columnspan=2, pady=10)

    def search_med():
        try:
            conn = mc.connect(host='localhost', user='root', passwd='12345678', database='pharmacy')
            cursor = conn.cursor()
            query = "select med_code, med_name, batch_no, avail_stock, exp_date from stock where med_name='{}'".format(mname_var.get())
            cursor.execute(query)
            rows = cursor.fetchall()
            
            # Clear existing data
            for item in med_tree.get_children():
                med_tree.delete(item)
            
            # Insert new data
            for row in rows:
                med_tree.insert("", "end", values=row)
                
            conn.close()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    Button(btn_frame_med, text='SEARCH', command=search_med, width=15).pack(side=LEFT, padx=10)

    def add_to_bill():
        try:
            conn = mc.connect(host='localhost', user='root', passwd='12345678', database='pharmacy')
            cursor = conn.cursor()
            
            # Get MRP
            cursor.execute("select mrp from stock where med_name='{}' and batch_no={}".format(mname_var.get(), batno_var.get()))
            res = cursor.fetchone()
            if res:
                mrp = float(res[0])
                qty = quantity_var.get()
                cost = mrp * qty
                
                # Decrease Stock
                cursor.execute("UPDATE stock SET avail_stock = avail_stock - {} WHERE med_name='{}' and batch_no={}".format(qty, mname_var.get(), batno_var.get()))
                conn.commit()
                
                # Save to temporary CSV for this bill
                filename = str(billno_var.get()) + '.csv'
                with open(filename, 'a', newline='') as f:
                    writer = csv.writer(f)
                    # Columns: billno, batch, name, qty, date, mrp, total
                    writer.writerow([billno_var.get(), batno_var.get(), mname_var.get(), qty, pdate_var.get(), mrp, cost])
                
                # Add to Treeview
                bill_tree.insert("", "end", values=(mname_var.get(), batno_var.get(), qty, mrp, cost))
            else:
                messagebox.showerror("Error", "Medicine not found or invalid batch number")
            
            conn.close()
            # Reset med fields
            mname_var.set('')
            quantity_var.set(0)
            batno_var.set(0)
        except Exception as e:
            messagebox.showerror("Error", str(e))

    Button(btn_frame_med, text='ADD', command=add_to_bill, width=15).pack(side=LEFT, padx=10)

    # Medicine Details Treeview
    med_detail_frame = Frame(left_frame, bg='grey40')
    med_detail_frame.pack(fill=BOTH, expand=True, pady=10)
    Label(med_detail_frame, text="Medicine Search Results", bg='grey40', fg='white').pack()
    
    med_columns = ("Code", "Name", "Batch", "Stock", "Exp Date")
    med_tree = ttk.Treeview(med_detail_frame, columns=med_columns, show="headings", height=5)
    
    for col in med_columns:
        med_tree.heading(col, text=col)
        med_tree.column(col, width=60)
        
    med_tree.pack(fill=BOTH, expand=True)


    # Right Side: Bill Display
    right_frame = Frame(main_frame, bg='grey40', border=5, relief='groove')
    right_frame.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)
    
    Label(right_frame, text='BILL RECEIPT', font=('TIMES NEW ROMAN', 15, 'bold'), bg='grey40', fg='white').pack(pady=5)

    # Treeview for Bill
    columns = ("Medicine", "Batch", "Qty", "Price", "Total")
    bill_tree = ttk.Treeview(right_frame, columns=columns, show="headings")
    
    for col in columns:
        bill_tree.heading(col, text=col)
        bill_tree.column(col, width=80)

    bill_tree.pack(fill=BOTH, expand=True, padx=5, pady=5)

    # Bottom Buttons
    button_frame = LabelFrame(window1, bg='skyblue')
    button_frame.pack(fill=X)
    button_frame.grid_columnconfigure((0,1,2,3), weight=1)

    def calculate_total():
        global total_amount
        total_amount = 0.0
        try:
            # Calculate from Treeview items to be consistent with display
            # Exclude the last row if it's already a total row from a previous calculation
            current_items = bill_tree.get_children()
            if current_items and bill_tree.item(current_items[-1], 'values')[0] == "TOTAL":
                bill_tree.delete(current_items[-1]) # Remove previous total row if exists
                current_items = bill_tree.get_children() # Re-get children after deletion

            for child in current_items:
                # Ensure the item has enough values and the total column is convertible to float
                values = bill_tree.item(child, 'values')
                if len(values) == 5: # Check if it's a regular item, not a previous total row
                    total_amount += float(values[4])
            
            # Display Total (maybe add a row or just show in message/label)
            # Adding a dummy row for total
            bill_tree.insert("", "end", values=("TOTAL", "", "", "", total_amount))
            
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def save_bill():
        try:
            conn = mc.connect(host='localhost', user='root', passwd='12345678', database='pharmacy')
            cursor = conn.cursor()
            query = "INSERT INTO bills (billno, date_of_purchase, total, patient_name) VALUES ({}, '{}', {}, '{}')".format(
                billno_var.get(), pdate_var.get(), total_amount, pname_var.get()
            )
            cursor.execute(query)
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", "Bill Saved Successfully")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def clear_form():
        pname_var.set('')
        billno_var.set(0)
        pdate_var.set('')
        # Clear Treeview
        for item in bill_tree.get_children():
            bill_tree.delete(item)
        # Clear CSV if needed, but maybe not strictly required for this session
        # If the CSV file is meant to be temporary for the current bill, it should be deleted here.
        filename = str(billno_var.get()) + '.csv'
        if os.path.exists(filename):
            os.remove(filename)

    def exit1():
        window1.destroy()
        op1.option()

    Button(button_frame, text='TOTAL', command=calculate_total, font=('TIMES NEW ROMAN', 15, 'bold')).grid(row=0, column=0, padx=20, pady=10)
    Button(button_frame, text='SAVE', command=save_bill, font=('TIMES NEW ROMAN', 15, 'bold')).grid(row=0, column=1, padx=20, pady=10)
    Button(button_frame, text='CLEAR', command=clear_form, font=('TIMES NEW ROMAN', 15, 'bold')).grid(row=0, column=2, padx=20, pady=10)
    Button(button_frame, text='EXIT', command=exit1, font=('TIMES NEW ROMAN', 15, 'bold')).grid(row=0, column=3, padx=20, pady=10)

    window1.mainloop()

if __name__ == "__main__":
    billing()