import tkinter as tk
from tkinter import ttk
import pymysql
from tkinter import messagebox


class Hospital():
    def __init__(self,root):
        self.root = root
        self.root.title("Hospital Management")

        self.width = self.root.winfo_screenwidth()
        self.height = self.root.winfo_screenheight()
        self.root.geometry(f"{self.width}x{self.height}+0+0")

        title = tk.Label(self.root, bg=self.clr(220,180,190), text="Hospital Management System",bd=3,relief="groove",font=("Arial",50,"bold"))
        title.pack(side="top",fill="x")

        # input frame
        inFrame = tk.Frame(self.root, bd=4, relief="groove", bg=self.clr(190,180,220))
        inFrame.place(width=self.width/3, height=self.height-180,x=20,y=100)

        idLb1= tk.Label(inFrame,text="Enter ID:", bg=self.clr(190,180,220),font=("Arial",15,"bold"))
        idLb1.grid(row=0,column=0,padx=20,pady=15)
        self.idIn= tk.Entry(inFrame, width=20, bd=2, font=("Arial",15))
        self.idIn.grid(row=0,column=1,padx=10,pady=15)

        nameLb1 = tk.Label(inFrame,text="Enter Name:", bg=self.clr(190,180,220),font=("Arial",15,"bold"))
        nameLb1.grid(row=1,column=0,padx=20, pady=15)
        self.nameIn = tk.Entry(inFrame, width=20, bd=2, font=("Arial",15))
        self.nameIn.grid(row=1, column=1, padx=10, pady=15)

        bgLb1 = tk.Label(inFrame,text="Enter B_Group:", bg=self.clr(190,180,220),font=("Arial",15,"bold"))
        bgLb1.grid(row=2, column=0, padx=20, pady=15)
        self.bgIn = tk.Entry(inFrame, width=20, bd=2, font=("Arial",15))
        self.bgIn.grid(row=2, column=1, padx=10, pady=15)

        disLb1 = tk.Label(inFrame,text="Disease:", bg=self.clr(190,180,220),font=("Arial",15,"bold"))
        disLb1.grid(row=3, column=0, padx=20, pady=15)
        self.disIn = tk.Entry(inFrame, width=20, bd=2, font=("Arial",15))
        self.disIn.grid(row=3, column=1, padx=10, pady=15)

        hpLb1 = tk.Label(inFrame,text="Health Points:", bg=self.clr(190,180,220),font=("Arial",15,"bold"))
        hpLb1.grid(row=4, column=0, padx=20, pady=15)
        self.hpIn = tk.Entry(inFrame, width=20, bd=2, font=("Arial",15))
        self.hpIn.grid(row=4, column=1, padx=10, pady=15)

        medLb1 = tk.Label(inFrame,text="Medication:", bg=self.clr(190,180,220),font=("Arial",15,"bold"))
        medLb1.grid(row=5, column=0, padx=20, pady=15)
        self.medIn = tk.Entry(inFrame, width=20, bd=2, font=("Arial",15))
        self.medIn.grid(row=5, column=1, padx=10, pady=15)

        addrLb1 = tk.Label(inFrame,text="Address:", bg=self.clr(190,180,220),font=("Arial",15,"bold"))
        addrLb1.grid(row=6, column=0, padx=20, pady=15)
        self.addrIn = tk.Entry(inFrame, width=20, bd=2, font=("Arial",15))
        self.addrIn.grid(row=6, column=1, padx=10, pady=15)

        okBtn = tk.Button(inFrame, text="Admit", command=self.insertFun, bd=2,  relief="raised", bg="gray", font=("Arial",20,"bold"),width=20)
        okBtn.grid(padx=30, pady=25, columnspan=2)

        # details frame
        self.detFrame = tk.Frame(self.root, bd=4, relief="groove", bg=self.clr(190,220,180))
        self.detFrame.place(width=self.width/2+110, height=self.height-180, x=self.width/3+60,y=100)

        pIdLb1 = tk.Label(self.detFrame, text="Patient ID", bg=self.clr(190,220,180), fon=("Arial",15))
        pIdLb1.grid(row=0, column=0, padx=10, pady=15)
        self.pIdIn= tk.Entry(self.detFrame, bd=1, width=12, font=("Arial",15))
        self.pIdIn.grid(row=0, column=1, padx=7, pady=15)

        medicBtn = tk.Button(self.detFrame,command=self.medicsFun, text="Medication", width=10, font=("Arial",15, "bold"), bd=2, relief="raised")
        medicBtn.grid(row=0, column=2, padx=8, pady=15)

        hpBtn = tk.Button(self.detFrame, command=self.hPointFun,text="H_Points", width=10, font=("Arial",15, "bold"), bd=2, relief="raised")
        hpBtn.grid(row=0, column=3, padx=8, pady=15)

        disBtn = tk.Button(self.detFrame,command=self.disFun, text="Discharge", width=10, font=("Arial",15, "bold"), bd=2, relief="raised")
        disBtn.grid(row=0, column=4, padx=8, pady=15)

        
        self.tabFun()

    def tabFun(self):
        self.tabFrame = tk.Frame(self.detFrame, bd=3, relief="ridge", bg="cyan")
        self.tabFrame.place(width=self.width/2+80, height=self.height-300, x=12,y=80)

        x_scroll= tk.Scrollbar(self.tabFrame, orient="horizontal")
        x_scroll.pack(side="bottom", fill="x")
        
        y_scroll = tk.Scrollbar(self.tabFrame,orient="vertical")
        y_scroll.pack(side="right", fill="y")

        self.table = ttk.Treeview(self.tabFrame,columns=("id","name","bGroup","disease","hPoint","medication","address"), xscrollcommand=x_scroll.set, yscrollcommand=y_scroll.set)

        x_scroll.config(command=self.table.xview)
        y_scroll.config(command=self.table.yview)

        self.table.heading("id",text="Patient_Id")
        self.table.heading("name", text="Patient Name")
        self.table.heading("bGroup", text="B_Group")
        self.table.heading("disease", text="Disease")
        self.table.heading("hPoint", text="Points")
        self.table.heading("medication", text="Medication")
        self.table.heading("address", text="Patient Address")
        self.table["show"]="headings"

        self.table.column("id", width=100)
        self.table.column("name", width=150)
        self.table.column("bGroup", width=100)
        self.table.column("disease", width=120)
        self.table.column("hPoint", width=60)
        self.table.column("medication", width=150)
        self.table.column("address", width=200)

        self.table.pack(fill="both", expand=1)

    def clr(self,r,g,b):
        return f"#{r:02x}{g:02x}{b:02x}"
    
    def insertFun(self):
        id = int(self.idIn.get())
        name = self.nameIn.get()
        bGroup = self.bgIn.get()
        disease = self.disIn.get()
        point = int(self.hpIn.get())
        medication = self.medIn.get()
        address = self.addrIn.get()

        if id and name and bGroup and disease and point and medication and address:

            try:
                self.dbFun()
                query= f"insert into hospital (id,medication,name,b_group,disease,h_points,address) value(%s,%s,%s,%s,%s,%s,%s)"
                self.cur.execute(query,(id,medication,name,bGroup,disease,point,address))
                self.con.commit()
                self.tabFun()
                self.table.delete(*self.table.get_children())
                self.cur.execute("select * from hospital where id=%s", id)
                data = self.cur.fetchone()
                self.table.insert('',tk.END,values=data)
                tk.messagebox.showinfo("Success", f"Patient {name} is admitted!")
                self.con.close()
                self.clearFun()

            except Exception as e:
                tk.messagebox.showerror("Error",f"Error: {e}")
        else:
            tk.messagebox.showerror("Error", "Fill all input fields!")

    def dbFun(self):
        self.con = pymysql.connect(host="localhost", user="root", passwd="@Server2025", database= "Hospital")
        self.cur= self.con.cursor()

    def clearFun(self):
        self.idIn.delete(0,tk.END)
        self.nameIn.delete(0,tk.END)
        self.bgIn.delete(0,tk.END)
        self.disIn.delete(0,tk.END)
        self.hpIn.delete(0,tk.END)
        self.medIn.delete(0,tk.END)
        self.addrIn.delete(0,tk.END)

    def medicsFun(self):
        pId = int(self.pIdIn.get())
        if pId:
            try:
                self.dbFun()
                query = f"select * from hospital where id = %s"
                self.cur.execute(query, pId)
                data = self.cur.fetchone()
                self.tabFun()
                self.table.delete(*self.table.get_children())
                self.table.insert('',tk.END,values=data)

            except Exception as e:
                tk.messagebox.showerror("Error",f"Error: {e}")

        else:
            tk.messagebox.showerror("Erro", "Must enter patient ID")

    def hPointFun(self):
        self.pointFrame = tk.Frame(self.root, bg="light gray", bd=3, relief="ridge")
        self.pointFrame.place(width=450, height= 150, x=570, y=200)

        lbl = tk.Label(self.pointFrame, text="Enter Point:", bg="light gray", font=("Arial",15,"bold"))
        lbl.grid(row=0, column=0, padx=10, pady=20)
        self.pointIn = tk.Entry(self.pointFrame, width=17, bd=2, font=("Arial", 15,"bold"))
        self.pointIn.grid(row=0, column=1, padx=10, pady=30)

        okBtn = tk.Button(self.pointFrame, command=self.addPoint,text="Add Point", bd=3, relief="raised", font=("Arial",20,"bold"), width=15)
        okBtn.grid(row=1, column=0, padx=20, pady=20)

    def addPoint(self):
        pId = int(self.pIdIn.get())
        point = int(self.pointIn.get())
        if pId:
            try:
                self.dbFun()
                query = f"select h_points from hospital where id =%s"
                self.cur.execute(query,pId)
                val = self.cur.fetchone()

                newPoint = val[0] + point
                query2 = f"update hospital set h_points=%s where id =%s"
                self.cur.execute(query2,(newPoint,pId))
                self.con.commit()
                self.tabFun()
                self.table.delete(*self.table.get_children())
                self.cur.execute("select * from hospital where id=%s", pId)
                row= self.cur.fetchone()
                self.table.insert('',tk.END,values=row)
                tk.messagebox.showinfo("Success", f"Health positionis updated for patient {pId}")
                self.con.close()
                self.pointFrame.destroy()

            except Exception as e:
                tk.messagebox.showerror("Error", f"Error: {e}")

        else:
            tk.messagebox.showerror("Error","Must enter patient ID")

    def disFun(self):
        pId = int(self.pIdIn.get())
        try:
            self.dbFun()
            query = f"delete from hospital where id = %s"
            self.cur.execute(query,pId)
            tk.messagebox.showinfo("Success", f"Patient {pId} is discharged from the hospital")

        except Exception as e:
            tk.messagebox.showerror("Error", f"Error: {e}")

        

root = tk.Tk()
obj = Hospital(root)
root.mainloop()