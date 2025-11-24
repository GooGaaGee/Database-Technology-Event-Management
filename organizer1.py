from tkinter import *
from tkinter import ttk
import mysql.connector
from tkinter import messagebox

class Organizer_Win:
    def __init__(self, root):
        self.root = root
        self.root.title("Event Management System")
        self.root.geometry("1465x835+230+80")
        
        # Variables for Organizer Details
        self.var_ref = StringVar()
        self.var_name = StringVar()
        self.var_address = StringVar()
        self.var_phone = StringVar()
        self.var_email = StringVar()
        self.var_company = StringVar()
        
        lbl_title = Label(self.root, text="Add Organizer Details", font=("times new roman", 38, "bold"), bg="blue", fg="white", bd=4, relief=RIDGE)
        lbl_title.place(x=0, y=0, width=1708, height=50)
        
        labelframleft = LabelFrame(self.root, bd=2, relief=RIDGE, text="Organizer Details", font=("times new roman", 12, "bold"), padx=2)
        labelframleft.place(x=5, y=50, width=420, height=780)
        
        # Organizer Reference
        ref_label = Label(labelframleft, text="Ref", font=("arial", 12, "bold"), padx=2, pady=6)
        ref_label.grid(row=0, column=0, sticky=W)
        txtRef = ttk.Entry(labelframleft, textvariable=self.var_ref, font=("arial", 13, "bold"), width=29, state="readonly")
        txtRef.grid(row=0, column=1)
        
        # Organizer Name
        name_label = Label(labelframleft, text="Name", font=("arial", 12, "bold"), padx=2, pady=6)
        name_label.grid(row=1, column=0, sticky=W)
        txtName = ttk.Entry(labelframleft, textvariable=self.var_name, font=("arial", 13, "bold"), width=29)
        txtName.grid(row=1, column=1)
        
        # Organizer Address
        address_label = Label(labelframleft, text="Address", font=("arial", 12, "bold"), padx=2, pady=6)
        address_label.grid(row=2, column=0, sticky=W)
        txtAddress = ttk.Entry(labelframleft, textvariable=self.var_address, font=("arial", 13, "bold"), width=29)
        txtAddress.grid(row=2, column=1)
        
        # Organizer Phone
        phone_label = Label(labelframleft, text="Phone Number", font=("arial", 12, "bold"), padx=2, pady=6)
        phone_label.grid(row=3, column=0, sticky=W)
        txtPhone = ttk.Entry(labelframleft, textvariable=self.var_phone, font=("arial", 13, "bold"), width=29)
        txtPhone.grid(row=3, column=1)
        
        # Organizer Email
        email_label = Label(labelframleft, text="Email", font=("arial", 12, "bold"), padx=2, pady=6)
        email_label.grid(row=4, column=0, sticky=W)
        txtEmail = ttk.Entry(labelframleft, textvariable=self.var_email, font=("arial", 13, "bold"), width=29)
        txtEmail.grid(row=4, column=1)
        
        # Organizer Company
        company_label = Label(labelframleft, text="Company", font=("arial", 12, "bold"), padx=2, pady=6)
        company_label.grid(row=5, column=0, sticky=W)
        txtCompany = ttk.Entry(labelframleft, textvariable=self.var_company, font=("arial", 13, "bold"), width=29)
        txtCompany.grid(row=5, column=1)
        
        btn_frame = Frame(labelframleft, bd=2, relief=RIDGE)
        btn_frame.place(x=0, y=300, width=412, height=40)
        
        # Buttons
        btnAdd = Button(btn_frame, text="Add", command=self.add_data, font=("arial", 12, "bold"), bg="blue", fg="white", width=9)
        btnAdd.grid(row=0, column=0, padx=1)
        
        btnUpdate = Button(btn_frame, text="Update", command=self.update, font=("arial", 12, "bold"), bg="blue", fg="white", width=9)
        btnUpdate.grid(row=0, column=1, padx=1)
        
        btnDelete = Button(btn_frame, text="Delete", command=self.mDelete, font=("arial", 12, "bold"), bg="blue", fg="white", width=9)
        btnDelete.grid(row=0, column=2, padx=1)
        
        btnReset = Button(btn_frame, text="Reset", command=self.reset, font=("arial", 12, "bold"), bg="blue", fg="white", width=9)
        btnReset.grid(row=0, column=3, padx=1)
        
        # Table for Organizer Details
        table_frame = LabelFrame(self.root, bd=2, relief=RIDGE, text="View Organizer Details & Search", font=("times new roman", 12, "bold"), padx=2)
        table_frame.place(x=435, y=50, width=990, height=780)
        
        lblSearchBy = Label(table_frame, font=("arial", 12, "bold"), text="Search By", bg="orange", fg="white")
        lblSearchBy.grid(row=0, column=0, sticky=W, padx=2)
        
        self.search_var = StringVar()
        combo_Search = ttk.Combobox(table_frame, textvariable=self.search_var, font=("arial", 12, "bold"), width=24, state="readonly")
        combo_Search["value"] = ("Ref", "Name", "Company")
        combo_Search.current(0)
        combo_Search.grid(row=0, column=1, padx=2)
        
        self.txt_search = StringVar()
        txtSearch = ttk.Entry(table_frame, textvariable=self.txt_search, font=("arial", 13, "bold"), width=34)
        txtSearch.grid(row=0, column=2, padx=2)
        
        btnSearch = Button(table_frame, text="Search", command=self.search, font=("arial", 12, "bold"), bg="blue", fg="white", width=13)
        btnSearch.grid(row=0, column=3, padx=1)
        
        btnShow = Button(table_frame, text="Show All", command=self.fetch_data, font=("arial", 12, "bold"), bg="blue", fg="white", width=13)
        btnShow.grid(row=0, column=4, padx=1)
        
        details_table = Frame(table_frame, bd=2, relief=RIDGE)
        details_table.place(x=0, y=50, width=975, height=650)
        
        scroll_x = ttk.Scrollbar(details_table, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(details_table, orient=VERTICAL)
        
        self.Organizer_Details_Table = ttk.Treeview(details_table, columns=("Ref", "Name", "Address", "Phone", "Email", "Company"),
                                                   xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
        
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        
        scroll_x.config(command=self.Organizer_Details_Table.xview)
        scroll_y.config(command=self.Organizer_Details_Table.yview)
        
        self.Organizer_Details_Table.heading("Ref", text="Refer No")
        self.Organizer_Details_Table.heading("Name", text="Name")
        self.Organizer_Details_Table.heading("Address", text="Address")
        self.Organizer_Details_Table.heading("Phone", text="Phone Number")
        self.Organizer_Details_Table.heading("Email", text="Email")
        self.Organizer_Details_Table.heading("Company", text="Company")
        
        self.Organizer_Details_Table["show"] = "headings"
        
        self.Organizer_Details_Table.column("Ref", width=100)
        self.Organizer_Details_Table.column("Name", width=100)
        self.Organizer_Details_Table.column("Address", width=100)
        self.Organizer_Details_Table.column("Phone", width=100)
        self.Organizer_Details_Table.column("Email", width=100)
        self.Organizer_Details_Table.column("Company", width=100)
        
        self.Organizer_Details_Table.pack(fill=BOTH, expand=1)
        self.fetch_data()
    
    def add_data(self):
        if self.var_name.get() == "" or self.var_address.get() == "":
            messagebox.showerror("Error", "All fields are required")
        else:
            try:
                conn = mysql.connector.connect(host="localhost", username="root", password="", database="event")
                my_cursor = conn.cursor()
                my_cursor.execute("INSERT INTO organizer (name, address, phone, email, company) VALUES (%s, %s, %s, %s, %s)",
                                  (self.var_name.get(), self.var_address.get(), self.var_phone.get(), self.var_email.get(), self.var_company.get()))
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success", "Organizer added successfully")
            except Exception as e:
                messagebox.showerror("Error", f"Error: {e}")
    
    def fetch_data(self):
        try:
            conn = mysql.connector.connect(host="localhost", username="root", password="", database="event")
            my_cursor = conn.cursor()
            my_cursor.execute("SELECT * FROM organizer")
            rows = my_cursor.fetchall()
            if len(rows) != 0:
                self.Organizer_Details_Table.delete(*self.Organizer_Details_Table.get_children())
                for row in rows:
                    self.Organizer_Details_Table.insert("", END, values=row)
                conn.commit()
            conn.close()
        except Exception as e:
            messagebox.showerror("Error", f"Error: {e}")
    
    def update(self):
        if self.var_name.get() == "" or self.var_address.get() == "":
            messagebox.showerror("Error", "All fields are required")
        else:
            try:
                conn = mysql.connector.connect(host="localhost", username="root", password="", database="event")
                my_cursor = conn.cursor()
                my_cursor.execute("UPDATE organizer SET name=%s, address=%s, phone=%s, email=%s, company=%s WHERE ref=%s",
                                  (self.var_name.get(), self.var_address.get(), self.var_phone.get(), self.var_email.get(), self.var_company.get(), self.var_ref.get()))
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success", "Organizer updated successfully")
            except Exception as e:
                messagebox.showerror("Error", f"Error: {e}")
    
    def mDelete(self):
        if self.var_ref.get() == "":
            messagebox.showerror("Error", "Please select an organizer reference to delete")
        else:
            try:
                conn = mysql.connector.connect(host="localhost", username="root", password="", database="event")
                my_cursor = conn.cursor()
                my_cursor.execute("DELETE FROM organizer WHERE ref=%s", (self.var_ref.get(),))
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success", "Organizer deleted successfully")
            except Exception as e:
                messagebox.showerror("Error", f"Error: {e}")
    
    def reset(self):
        self.var_ref.set("")
        self.var_name.set("")
        self.var_address.set("")
        self.var_phone.set("")
        self.var_email.set("")
        self.var_company.set("")
    
    def search(self):
        try:
            conn = mysql.connector.connect(host="localhost", username="root", password="", database="event")
            my_cursor = conn.cursor()
            my_cursor.execute("SELECT * FROM organizer WHERE " + str(self.search_var.get()) + " LIKE '%" + str(self.txt_search.get()) + "%'")
            rows = my_cursor.fetchall()
            if len(rows) != 0:
                self.Organizer_Details_Table.delete(*self.Organizer_Details_Table.get_children())
                for row in rows:
                    self.Organizer_Details_Table.insert("", END, values=row)
                conn.commit()
            conn.close()
        except Exception as e:
            messagebox.showerror("Error", f"Error: {e}")
    
# To run the program
if __name__ == "__main__":
    root = Tk()
    obj = Organizer_Win(root)
    root.mainloop()
