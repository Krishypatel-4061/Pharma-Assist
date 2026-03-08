from tkinter import *
from tkinter import messagebox
import op1  # Imports the menu file

def login():
    window = Tk()
    # Get screen dimensions
    width1 = window.winfo_screenwidth()
    height1 = window.winfo_screenheight()
    
    # Set geometry to full screen size but allow resizing
    window.geometry("%dx%d" % (width1, height1))
    window.title('Pharma Assist - Login')

    # Main Canvas for Background (Static)
    # Using a professional medical blue color
    canvas1 = Canvas(window, width=width1, height=height1, bg='#e0f7fa', highlightthickness=0)
    canvas1.pack(fill="both", expand=True)

    # Branding Title at the top
    # Placing it relative to the screen width/height
    canvas1.create_text(width1/2, height1*0.15, text="PHARMA ASSIST", font=('Helvetica', 40, 'bold'), fill='#00695c')

    # Login Card Frame - Centered
    # Using a clean white card look
    login_frame = Frame(window, bg='white', bd=0)
    login_frame.place(relx=0.5, rely=0.5, anchor=CENTER, width=400, height=450)
    
    # Add a subtle shadow effect (simulated with a darker frame behind)
    shadow_frame = Frame(window, bg='#b0bec5', bd=0)
    shadow_frame.place(relx=0.5, rely=0.5, anchor=CENTER, width=404, height=454)
    # Raise the login frame above the shadow
    login_frame.lift()

    # Login Credentials
    u_name = "pharma"
    passwd = "12345"

    name_var = StringVar()
    passw_var = StringVar()

    def on_enter(e):
        e.widget['background'] = '#00796b'

    def on_leave(e):
        e.widget['background'] = '#009688'

    def submit():
        name = name_var.get()
        password = passw_var.get()
        
        if name == u_name and password == passwd:
            messagebox.showinfo('Success', 'Login Successful!')
            window.destroy()
            op1.option() # Opens the option window
        elif u_name != name or passwd != password:
            messagebox.showerror('Error', 'Invalid Username or Password')
            passw_var.set("")

    # UI Elements inside the centered frame
    
    # Header inside card
    Label(login_frame, text="Sign In", font=('Helvetica', 22, 'bold'), bg='white', fg='#37474f').pack(pady=(40, 10))
    Label(login_frame, text="Access your dashboard", font=('Helvetica', 11), bg='white', fg='#78909c').pack(pady=(0, 30))

    # Username Field
    def focus_in_user(event):
        if name_var.get() == 'Username':
            name_var.set('')
            user_entry.config(fg='black')
            
    def focus_out_user(event):
        if name_var.get() == '':
            name_var.set('Username')
            user_entry.config(fg='grey')

    user_frame = Frame(login_frame, bg='white')
    user_frame.pack(pady=10, padx=40, fill='x')
    
    Label(user_frame, text="Username", font=('Helvetica', 10, 'bold'), bg='white', fg='#37474f').pack(anchor='w')
    user_entry = Entry(user_frame, textvariable=name_var, font=('Helvetica', 12), bd=0, bg='white', fg='black', highlightthickness=1, highlightbackground='#cfd8dc', highlightcolor='#009688')
    user_entry.pack(fill='x', ipady=8, pady=(5, 0))
    
    # Password Field
    pass_frame = Frame(login_frame, bg='white')
    pass_frame.pack(pady=10, padx=40, fill='x')
    
    Label(pass_frame, text="Password", font=('Helvetica', 10, 'bold'), bg='white', fg='#37474f').pack(anchor='w')
    pass_entry = Entry(pass_frame, textvariable=passw_var, font=('Helvetica', 12), bd=0, bg='white', fg='black', show='*', highlightthickness=1, highlightbackground='#cfd8dc', highlightcolor='#009688')
    pass_entry.pack(fill='x', ipady=8, pady=(5, 0))
    
    # Submit Button
    submit_btn = Button(login_frame, text='LOGIN', command=submit, font=('Helvetica', 12, 'bold'), bg='#009688', fg='white', activebackground='#00796b', activeforeground='white', bd=0, cursor='hand2')
    submit_btn.pack(pady=30, padx=40, fill='x', ipady=5)
    
    # Hover effects
    submit_btn.bind("<Enter>", on_enter)
    submit_btn.bind("<Leave>", on_leave)

    window.mainloop()

if __name__ == "__main__":
    login()