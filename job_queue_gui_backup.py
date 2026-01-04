"""
โปรแกรมจองคิวงาน - GUI Version (Job Queue Booking System - GUI)
ระบบจองคิวงานอัตโนมัติสำหรับการให้บริการ พร้อม JSON Database

เลเยอร์ GUI ที่แยกออกจาก Business Logic
(Separated GUI layer from Business Logic)
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from datetime import datetime

# Import business logic
from job_queue_logic import JobQueueLogic


class JobQueueApp:
    def __init__(self, root):
        self.root = root
        self.root.title("ระบบจองคิวงาน - Job Queue System")
        self.root.geometry("1200x700")
        self.root.configure(bg="#f0f0f0")
        
        # ตั้งค่า style
        self.setup_style()
        
        # สร้าง logic instance
        self.logic = JobQueueLogic()
        
        # สร้าง GUI
        self.create_ui()
        
    def setup_style(self):
        """ตั้งค่ารูปแบบของ GUI"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # สีหลัก
        self.primary_color = "#2E86AB"
        self.secondary_color = "#A23B72"
        self.success_color = "#06A77D"
        self.danger_color = "#D62828"
        self.bg_color = "#f0f0f0"
        self.light_color = "#E8E8E8"
        
        # Configure button style
        style.configure('Primary.TButton', font=('Arial', 10, 'bold'))
        style.configure('Success.TButton', font=('Arial', 10, 'bold'))
        style.configure('Danger.TButton', font=('Arial', 10, 'bold'))
        
    def create_ui(self):
        """สร้างส่วนประกอบของ GUI"""
        # Header
        self.create_header()
        
        # Main container with notebook (tabs)
        self.create_tabs()
        
    def create_header(self):
        """สร้างส่วนหัวของแอพ"""
        header = tk.Frame(self.root, bg=self.primary_color, height=80)
        header.pack(fill=tk.X, side=tk.TOP)
        header.pack_propagate(False)
        
        title = tk.Label(
            header, 
            text="📋 ระบบจองคิวงาน",
            font=('Arial', 24, 'bold'),
            bg=self.primary_color,
            fg="white"
        )
        title.pack(pady=10)
        
        subtitle = tk.Label(
            header,
            text="Job Queue Booking System - ระบบสมบูรณ์กับ Database JSON",
            font=('Arial', 10),
            bg=self.primary_color,
            fg="#E0E0E0"
        )
        subtitle.pack()
        
    def create_tabs(self):
        """สร้าง Tab สำหรับแบ่งหน้าที่ต่างๆ"""
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Tab 1: จองคิวงาน
        self.tab_book = ttk.Frame(notebook)
        notebook.add(self.tab_book, text="📝 จองคิวงาน")
        self.create_book_tab()
        
        # Tab 2: ดูรายการทั้งหมด
        self.tab_view = ttk.Frame(notebook)
        notebook.add(self.tab_view, text="📊 ดูรายการทั้งหมด")
        self.create_view_tab()
        
        # Tab 3: ค้นหาและอัปเดต
        self.tab_search = ttk.Frame(notebook)
        notebook.add(self.tab_search, text="🔍 ค้นหา/อัปเดต")
        self.create_search_tab()
        
        # Tab 4: สถิติ
        self.tab_stats = ttk.Frame(notebook)
        notebook.add(self.tab_stats, text="📈 สถิติ")
        self.create_stats_tab()
        
        # Tab 5: คำนวนราคา
        self.tab_calc = ttk.Frame(notebook)
        notebook.add(self.tab_calc, text="💰 คำนวนราคา")
        self.create_price_calc_tab()
        
        # Tab 6: จัดการพนักงาน
        self.tab_employee = ttk.Frame(notebook)
        notebook.add(self.tab_employee, text="👥 พนักงาน")
        self.create_employee_tab()
        
    def create_book_tab(self):
        """สร้าง Tab สำหรับจองคิวงาน"""
        # ใช้ Frame เพื่อจัดเรียง
        main_frame = tk.Frame(self.tab_book, bg=self.bg_color)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # ส่วนป้อนข้อมูล
        form_frame = tk.LabelFrame(
            main_frame, 
            text="ป้อนข้อมูลงาน (Job Information)",
            font=('Arial', 12, 'bold'),
            bg=self.bg_color,
            fg=self.primary_color
        )
        form_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # ชื่อลูกค้า
        tk.Label(form_frame, text="ชื่อลูกค้า:", font=('Arial', 10), bg=self.bg_color).grid(row=0, column=0, sticky="W", padx=10, pady=8)
        self.entry_customer = tk.Entry(form_frame, font=('Arial', 10), width=30)
        self.entry_customer.grid(row=0, column=1, padx=10, pady=8)
        
        # ประเภทงาน
        tk.Label(form_frame, text="ประเภทงาน:", font=('Arial', 10), bg=self.bg_color).grid(row=1, column=0, sticky="W", padx=10, pady=8)
        self.entry_job_type = tk.Entry(form_frame, font=('Arial', 10), width=30)
        self.entry_job_type.grid(row=1, column=1, padx=10, pady=8)
        
        # ค่าบริการ
        tk.Label(form_frame, text="ค่าบริการ (บาท):", font=('Arial', 10), bg=self.bg_color).grid(row=2, column=0, sticky="W", padx=10, pady=8)
        self.entry_cost = tk.Entry(form_frame, font=('Arial', 10), width=30)
        self.entry_cost.grid(row=2, column=1, padx=10, pady=8)
        
        # ระยะเวลา
        tk.Label(form_frame, text="ระยะเวลา (นาที):", font=('Arial', 10), bg=self.bg_color).grid(row=3, column=0, sticky="W", padx=10, pady=8)
        self.entry_duration = tk.Entry(form_frame, font=('Arial', 10), width=30)
        self.entry_duration.grid(row=3, column=1, padx=10, pady=8)
        
        # ความสำคัญ
        tk.Label(form_frame, text="ความสำคัญ (1-5):", font=('Arial', 10), bg=self.bg_color).grid(row=4, column=0, sticky="W", padx=10, pady=8)
        self.var_priority = tk.StringVar(value="3")
        priority_combo = ttk.Combobox(form_frame, textvariable=self.var_priority, values=["1", "2", "3", "4", "5"], width=28, state="readonly")
        priority_combo.grid(row=4, column=1, padx=10, pady=8)
        
        # ปุ่มจองงาน
        button_frame = tk.Frame(form_frame, bg=self.bg_color)
        button_frame.grid(row=5, column=0, columnspan=2, pady=15)
        
        btn_submit = tk.Button(
            button_frame,
            text="✅ จองคิวงาน",
            bg=self.success_color,
            fg="white",
            font=('Arial', 11, 'bold'),
            padx=20,
            pady=10,
            command=self.book_job,
            cursor="hand2"
        )
        btn_submit.pack(side=tk.LEFT, padx=10)
        
        btn_clear = tk.Button(
            button_frame,
            text="🔄 ล้างข้อมูล",
            bg="#95959F",
            fg="white",
            font=('Arial', 11, 'bold'),
            padx=20,
            pady=10,
            command=self.clear_form,
            cursor="hand2"
        )
        btn_clear.pack(side=tk.LEFT, padx=10)
        
    def create_view_tab(self):
        """สร้าง Tab สำหรับดูรายการทั้งหมด"""
        main_frame = tk.Frame(self.tab_view, bg=self.bg_color)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # ปุ่มรีเฟรช
        button_frame = tk.Frame(main_frame, bg=self.bg_color)
        button_frame.pack(fill=tk.X, padx=10, pady=10)
        
        btn_refresh = tk.Button(
            button_frame,
            text="🔄 รีเฟรช",
            bg=self.primary_color,
            fg="white",
            font=('Arial', 10, 'bold'),
            padx=15,
            pady=8,
            command=self.refresh_view_tab,
            cursor="hand2"
        )
        btn_refresh.pack(side=tk.LEFT)
        
        # Treeview สำหรับแสดงรายการ
        tree_frame = tk.Frame(main_frame, bg=self.bg_color)
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(tree_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Treeview
        columns = ('ID', 'ชื่อ', 'ประเภท', 'ค่าบริการ', 'ระยะเวลา', 'ความสำคัญ', 'สถานะ')
        self.tree_view = ttk.Treeview(
            tree_frame,
            columns=columns,
            height=15,
            yscrollcommand=scrollbar.set
        )
        scrollbar.config(command=self.tree_view.yview)
        
        # กำหนดหัวคอลัมน์
        self.tree_view.column("#0", width=0, stretch=tk.NO)
        self.tree_view.column("ID", anchor=tk.CENTER, width=60)
        self.tree_view.column("ชื่อ", anchor=tk.W, width=120)
        self.tree_view.column("ประเภท", anchor=tk.W, width=120)
        self.tree_view.column("ค่าบริการ", anchor=tk.CENTER, width=80)
        self.tree_view.column("ระยะเวลา", anchor=tk.CENTER, width=70)
        self.tree_view.column("ความสำคัญ", anchor=tk.CENTER, width=70)
        self.tree_view.column("สถานะ", anchor=tk.CENTER, width=100)
        
        self.tree_view.heading("#0", text="", anchor=tk.W)
        self.tree_view.heading("ID", text="ID", anchor=tk.CENTER)
        self.tree_view.heading("ชื่อ", text="ชื่อลูกค้า", anchor=tk.W)
        self.tree_view.heading("ประเภท", text="ประเภทงาน", anchor=tk.W)
        self.tree_view.heading("ค่าบริการ", text="ค่าบริการ", anchor=tk.CENTER)
        self.tree_view.heading("ระยะเวลา", text="ระยะเวลา", anchor=tk.CENTER)
        self.tree_view.heading("ความสำคัญ", text="ความสำคัญ", anchor=tk.CENTER)
        self.tree_view.heading("สถานะ", text="สถานะ", anchor=tk.CENTER)
        
        self.tree_view.pack(fill=tk.BOTH, expand=True)
        
        # เรียกใช้ฟังก์ชันเพื่อแสดงข้อมูล
        self.refresh_view_tab()
        
    def create_search_tab(self):
        """สร้าง Tab สำหรับค้นหา/อัปเดต"""
        main_frame = tk.Frame(self.tab_search, bg=self.bg_color)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # ส่วนค้นหา
        search_frame = tk.LabelFrame(
            main_frame,
            text="ค้นหาและอัปเดตงาน (Search & Update Job)",
            font=('Arial', 12, 'bold'),
            bg=self.bg_color,
            fg=self.primary_color
        )
        search_frame.pack(fill=tk.X, padx=10, pady=10)
        
        # ค้นหาตาม ID
        tk.Label(search_frame, text="ค้นหาตาม ID:", font=('Arial', 10), bg=self.bg_color).grid(row=0, column=0, sticky="W", padx=10, pady=8)
        self.entry_search_id = tk.Entry(search_frame, font=('Arial', 10), width=20)
        self.entry_search_id.grid(row=0, column=1, padx=10, pady=8, sticky="W")
        
        btn_search = tk.Button(
            search_frame,
            text="🔍 ค้นหา",
            bg=self.primary_color,
            fg="white",
            font=('Arial', 10, 'bold'),
            padx=15,
            pady=8,
            command=self.search_job,
            cursor="hand2"
        )
        btn_search.grid(row=0, column=2, padx=10, pady=8)
        
        btn_delete = tk.Button(
            search_frame,
            text="🗑️  ลบงาน",
            bg=self.danger_color,
            fg="white",
            font=('Arial', 10, 'bold'),
            padx=15,
            pady=8,
            command=self.delete_job,
            cursor="hand2"
        )
        btn_delete.grid(row=0, column=3, padx=10, pady=8)
        
        # ส่วนแสดงผลค้นหา
        result_frame = tk.LabelFrame(
            main_frame,
            text="ผลการค้นหา (Search Result)",
            font=('Arial', 12, 'bold'),
            bg=self.bg_color,
            fg=self.primary_color
        )
        result_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(result_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Treeview
        columns = ('ID', 'ชื่อ', 'ประเภท', 'ค่าบริการ', 'ระยะเวลา', 'ความสำคัญ', 'สถานะ')
        self.tree_search = ttk.Treeview(
            result_frame,
            columns=columns,
            height=10,
            yscrollcommand=scrollbar.set
        )
        scrollbar.config(command=self.tree_search.yview)
        
        self.tree_search.column("#0", width=0, stretch=tk.NO)
        self.tree_search.column("ID", anchor=tk.CENTER, width=60)
        self.tree_search.column("ชื่อ", anchor=tk.W, width=120)
        self.tree_search.column("ประเภท", anchor=tk.W, width=120)
        self.tree_search.column("ค่าบริการ", anchor=tk.CENTER, width=80)
        self.tree_search.column("ระยะเวลา", anchor=tk.CENTER, width=70)
        self.tree_search.column("ความสำคัญ", anchor=tk.CENTER, width=70)
        self.tree_search.column("สถานะ", anchor=tk.CENTER, width=100)
        
        self.tree_search.heading("#0", text="", anchor=tk.W)
        self.tree_search.heading("ID", text="ID", anchor=tk.CENTER)
        self.tree_search.heading("ชื่อ", text="ชื่อลูกค้า", anchor=tk.W)
        self.tree_search.heading("ประเภท", text="ประเภทงาน", anchor=tk.W)
        self.tree_search.heading("ค่าบริการ", text="ค่าบริการ", anchor=tk.CENTER)
        self.tree_search.heading("ระยะเวลา", text="ระยะเวลา", anchor=tk.CENTER)
        self.tree_search.heading("ความสำคัญ", text="ความสำคัญ", anchor=tk.CENTER)
        self.tree_search.heading("สถานะ", text="สถานะ", anchor=tk.CENTER)
        
        self.tree_search.pack(fill=tk.BOTH, expand=True)
        
        # ส่วนอัปเดตสถานะ
        update_frame = tk.LabelFrame(
            main_frame,
            text="อัปเดตสถานะ (Update Status)",
            font=('Arial', 12, 'bold'),
            bg=self.bg_color,
            fg=self.primary_color
        )
        update_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Label(update_frame, text="สถานะใหม่:", font=('Arial', 10), bg=self.bg_color).pack(side=tk.LEFT, padx=10, pady=10)
        self.var_status = tk.StringVar(value="รอดำเนินการ")
        status_combo = ttk.Combobox(
            update_frame,
            textvariable=self.var_status,
            values=["รอดำเนินการ", "กำลังดำเนินการ", "เสร็จสิ้น", "ยกเลิก"],
            width=25,
            state="readonly"
        )
        status_combo.pack(side=tk.LEFT, padx=10, pady=10)
        
        btn_update = tk.Button(
            update_frame,
            text="✏️  อัปเดตสถานะ",
            bg=self.secondary_color,
            fg="white",
            font=('Arial', 10, 'bold'),
            padx=15,
            pady=8,
            command=self.update_status,
            cursor="hand2"
        )
        btn_update.pack(side=tk.LEFT, padx=10, pady=10)
        
    def create_stats_tab(self):
        """สร้าง Tab สำหรับสถิติ"""
        main_frame = tk.Frame(self.tab_stats, bg=self.bg_color)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # ปุ่มรีเฟรช
        button_frame = tk.Frame(main_frame, bg=self.bg_color)
        button_frame.pack(fill=tk.X, padx=10, pady=10)
        
        btn_refresh = tk.Button(
            button_frame,
            text="🔄 รีเฟรช",
            bg=self.primary_color,
            fg="white",
            font=('Arial', 10, 'bold'),
            padx=15,
            pady=8,
            command=self.update_stats,
            cursor="hand2"
        )
        btn_refresh.pack(side=tk.LEFT)
        
        # ส่วนแสดงสถิติ
        self.stats_text = scrolledtext.ScrolledText(
            main_frame,
            font=('Courier', 11),
            height=25,
            bg="white",
            fg=self.primary_color,
            relief=tk.SUNKEN,
            borderwidth=2
        )
        self.stats_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.update_stats()
        
    def book_job(self):
        """ฟังก์ชันจองคิวงาน"""
        try:
            customer_name = self.entry_customer.get().strip()
            job_type = self.entry_job_type.get().strip()
            cost_str = self.entry_cost.get().strip()
            duration_str = self.entry_duration.get().strip()
            priority = self.var_priority.get()
            
            # ใช้ logic สำหรับจองงาน
            new_job = self.logic.add_job(customer_name, job_type, cost_str, duration_str, priority)
            
            messagebox.showinfo("✅ สำเร็จ", f"จองคิวงานสำเร็จ!\nID งาน: {new_job['job_id']}")
            self.clear_form()
            
        except ValueError as e:
            messagebox.showwarning("⚠️  เตือน", str(e))
        except Exception as e:
            messagebox.showerror("❌ ข้อผิดพลาด", str(e))
            
    def clear_form(self):
        """ล้างฟอร์ม"""
        self.entry_customer.delete(0, tk.END)
        self.entry_job_type.delete(0, tk.END)
        self.entry_cost.delete(0, tk.END)
        self.entry_duration.delete(0, tk.END)
        self.var_priority.set("3")
        
    def refresh_view_tab(self):
        """อัปเดตรายการในแท็บ View"""
        for item in self.tree_view.get_children():
            self.tree_view.delete(item)
        
        for job in self.logic.get_all_jobs():
            self.tree_view.insert(
                "",
                tk.END,
                values=(
                    job['job_id'],
                    job['customer_name'],
                    job['job_type'],
                    f"{job['cost']:.2f}",
                    job['duration'],
                    job['priority'],
                    job['status']
                )
            )
            
    def search_job(self):
        """ค้นหาคิวงาน"""
        try:
            job_id_str = self.entry_search_id.get().strip()
            
            if not job_id_str:
                messagebox.showwarning("⚠️  เตือน", "กรุณาใส่ ID งาน")
                return
            
            for item in self.tree_search.get_children():
                self.tree_search.delete(item)
            
            # ใช้ logic ค้นหา
            job = self.logic.find_job(int(job_id_str))
            
            if job:
                self.tree_search.insert(
                    "",
                    tk.END,
                    values=(
                        job['job_id'],
                        job['customer_name'],
                        job['job_type'],
                        f"{job['cost']:.2f}",
                        job['duration'],
                        job['priority'],
                        job['status']
                    )
                )
            else:
                messagebox.showinfo("ℹ️  ข้อมูล", "ไม่พบ ID งานนี้ในระบบ")
                
        except ValueError:
            messagebox.showerror("❌ ข้อผิดพลาด", "กรุณาใส่ ID ที่เป็นตัวเลข")
            
    def delete_job(self):
        """ลบคิวงาน"""
        try:
            job_id_str = self.entry_search_id.get().strip()
            
            if not job_id_str:
                messagebox.showwarning("⚠️  เตือน", "กรุณาใส่ ID งาน")
                return
            
            if messagebox.askyesno("ยืนยัน", "คุณแน่ใจหรือไม่ที่จะลบงานนี้?"):
                # ใช้ logic ลบ
                if self.logic.delete_job(int(job_id_str)):
                    messagebox.showinfo("✅ สำเร็จ", "ลบงานสำเร็จ")
                    self.entry_search_id.delete(0, tk.END)
                    self.search_job()
                    self.refresh_view_tab()
                else:
                    messagebox.showinfo("ℹ️  ข้อมูล", "ไม่พบ ID งานนี้ในระบบ")
                
        except ValueError:
            messagebox.showerror("❌ ข้อผิดพลาด", "กรุณาใส่ ID ที่เป็นตัวเลข")
            
    def update_status(self):
        """อัปเดตสถานะงาน"""
        try:
            job_id_str = self.entry_search_id.get().strip()
            
            if not job_id_str:
                messagebox.showwarning("⚠️  เตือน", "กรุณาใส่ ID งาน")
                return
            
            new_status = self.var_status.get()
            
            # ใช้ logic อัปเดต
            result = self.logic.update_job_status(int(job_id_str), new_status)
            
            if result:
                messagebox.showinfo("✅ สำเร็จ", f"อัปเดตสถานะจาก '{result['old_status']}' เป็น '{result['new_status']}'")
                self.search_job()
                self.refresh_view_tab()
            else:
                messagebox.showinfo("ℹ️  ข้อมูล", "ไม่พบ ID งานนี้ในระบบ")
            
        except ValueError:
            messagebox.showerror("❌ ข้อผิดพลาด", "กรุณาใส่ ID ที่เป็นตัวเลข")
            
    def update_stats(self):
        """อัปเดตสถิติ"""
        self.stats_text.config(state=tk.NORMAL)
        self.stats_text.delete(1.0, tk.END)
        
        # ใช้ logic สำหรับคำนวนสถิติ
        stats_text = self.logic.get_statistics_text()
        self.stats_text.insert(tk.END, stats_text)
        self.stats_text.config(state=tk.DISABLED)

def main():
        """สร้าง Tab สำหรับคำนวนราคา"""
        main_frame = tk.Frame(self.tab_calc, bg=self.bg_color)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # ส่วนป้อนข้อมูล
        calc_frame = tk.LabelFrame(
            main_frame,
            text="คำนวนราคา (Price Calculator)",
            font=('Arial', 12, 'bold'),
            bg=self.bg_color,
            fg=self.primary_color
        )
        calc_frame.pack(fill=tk.X, padx=10, pady=10)
        
        # ราคาปกติ
        tk.Label(calc_frame, text="ราคาปกติ (บาท):", font=('Arial', 10), bg=self.bg_color).grid(row=0, column=0, sticky="W", padx=10, pady=8)
        self.entry_price = tk.Entry(calc_frame, font=('Arial', 10), width=20)
        self.entry_price.grid(row=0, column=1, padx=10, pady=8, sticky="W")
        
        # ส่วนลด (%)
        tk.Label(calc_frame, text="ส่วนลด (%):", font=('Arial', 10), bg=self.bg_color).grid(row=1, column=0, sticky="W", padx=10, pady=8)
        self.entry_discount = tk.Entry(calc_frame, font=('Arial', 10), width=20)
        self.entry_discount.insert(0, "0")
        self.entry_discount.grid(row=1, column=1, padx=10, pady=8, sticky="W")
        
        # ภาษีอากร (%)
        tk.Label(calc_frame, text="ภาษีอากร (%):", font=('Arial', 10), bg=self.bg_color).grid(row=2, column=0, sticky="W", padx=10, pady=8)
        self.entry_tax = tk.Entry(calc_frame, font=('Arial', 10), width=20)
        self.entry_tax.insert(0, "7")
        self.entry_tax.grid(row=2, column=1, padx=10, pady=8, sticky="W")
        
        # ปุ่มคำนวน
        btn_calc = tk.Button(
            calc_frame,
            text="🧮 คำนวน",
            bg=self.primary_color,
            fg="white",
            font=('Arial', 11, 'bold'),
            padx=15,
            pady=8,
            command=self.calculate_price,
            cursor="hand2"
        )
        btn_calc.grid(row=3, column=0, columnspan=2, padx=10, pady=15)
        
        # ผลลัพธ์
        result_frame = tk.LabelFrame(
            main_frame,
            text="ผลการคำนวน (Calculation Result)",
            font=('Arial', 12, 'bold'),
            bg=self.bg_color,
            fg=self.primary_color
        )
        result_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.calc_result = tk.Text(result_frame, height=15, font=('Courier', 11), bg="white", fg=self.primary_color)
        self.calc_result.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    def calculate_price(self):
        """คำนวนราคา"""
        try:
            price = float(self.entry_price.get().strip() or "0")
            discount_pct = float(self.entry_discount.get().strip() or "0")
            tax_pct = float(self.entry_tax.get().strip() or "7")
            
            # ใช้ logic สำหรับคำนวน
            result_text = self.logic.get_price_calc_text(price, discount_pct, tax_pct)
            
            self.calc_result.config(state=tk.NORMAL)
            self.calc_result.delete(1.0, tk.END)
            self.calc_result.insert(tk.END, result_text)
            self.calc_result.config(state=tk.DISABLED)
            
        except ValueError as e:
            messagebox.showerror("❌ ข้อผิดพลาด", str(e))
    
    def create_employee_tab(self):
        """สร้าง Tab สำหรับจัดการพนักงาน"""
        main_frame = tk.Frame(self.tab_employee, bg=self.bg_color)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # ส่วนป้อนข้อมูล
        form_frame = tk.LabelFrame(
            main_frame,
            text="เพิ่มพนักงานใหม่ (Add New Employee)",
            font=('Arial', 12, 'bold'),
            bg=self.bg_color,
            fg=self.primary_color
        )
        form_frame.pack(fill=tk.X, padx=10, pady=10)
        
        # ชื่อพนักงาน
        tk.Label(form_frame, text="ชื่อพนักงาน:", font=('Arial', 10), bg=self.bg_color).grid(row=0, column=0, sticky="W", padx=10, pady=8)
        self.entry_emp_name = tk.Entry(form_frame, font=('Arial', 10), width=25)
        self.entry_emp_name.grid(row=0, column=1, padx=10, pady=8)
        
        # ตำแหน่ง
        tk.Label(form_frame, text="ตำแหน่ง:", font=('Arial', 10), bg=self.bg_color).grid(row=1, column=0, sticky="W", padx=10, pady=8)
        self.entry_emp_position = tk.Entry(form_frame, font=('Arial', 10), width=25)
        self.entry_emp_position.grid(row=1, column=1, padx=10, pady=8)
        
        # เลขที่ phone
        tk.Label(form_frame, text="เบอร์โทร:", font=('Arial', 10), bg=self.bg_color).grid(row=2, column=0, sticky="W", padx=10, pady=8)
        self.entry_emp_phone = tk.Entry(form_frame, font=('Arial', 10), width=25)
        self.entry_emp_phone.grid(row=2, column=1, padx=10, pady=8)
        
        # เงินเดือน
        tk.Label(form_frame, text="เงินเดือน (บาท):", font=('Arial', 10), bg=self.bg_color).grid(row=3, column=0, sticky="W", padx=10, pady=8)
        self.entry_emp_salary = tk.Entry(form_frame, font=('Arial', 10), width=25)
        self.entry_emp_salary.grid(row=3, column=1, padx=10, pady=8)
        
        # ปุ่ม
        button_frame = tk.Frame(form_frame, bg=self.bg_color)
        button_frame.grid(row=4, column=0, columnspan=2, pady=15)
        
        btn_add = tk.Button(
            button_frame,
            text="✅ เพิ่มพนักงาน",
            bg=self.success_color,
            fg="white",
            font=('Arial', 10, 'bold'),
            padx=15,
            pady=8,
            command=self.add_employee,
            cursor="hand2"
        )
        btn_add.pack(side=tk.LEFT, padx=10)
        
        btn_clear = tk.Button(
            button_frame,
            text="🔄 ล้างข้อมูล",
            bg="#95959F",
            fg="white",
            font=('Arial', 10, 'bold'),
            padx=15,
            pady=8,
            command=self.clear_employee_form,
            cursor="hand2"
        )
        btn_clear.pack(side=tk.LEFT, padx=10)
        
        # ส่วนแสดงรายการพนักงาน
        list_frame = tk.LabelFrame(
            main_frame,
            text="รายการพนักงาน (Employee List)",
            font=('Arial', 12, 'bold'),
            bg=self.bg_color,
            fg=self.primary_color
        )
        list_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # ปุ่มรีเฟรช
        btn_refresh = tk.Button(
            list_frame,
            text="🔄 รีเฟรช",
            bg=self.primary_color,
            fg="white",
            font=('Arial', 9, 'bold'),
            padx=10,
            pady=5,
            command=self.refresh_employee_list,
            cursor="hand2"
        )
        btn_refresh.pack(pady=5)
        
        # Treeview สำหรับแสดงพนักงาน
        tree_frame = tk.Frame(list_frame, bg=self.bg_color)
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        scrollbar = ttk.Scrollbar(tree_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        columns = ('ID', 'ชื่อ', 'ตำแหน่ง', 'เบอร์โทร', 'เงินเดือน')
        self.tree_employee = ttk.Treeview(
            tree_frame,
            columns=columns,
            height=10,
            yscrollcommand=scrollbar.set
        )
        scrollbar.config(command=self.tree_employee.yview)
        
        self.tree_employee.column("#0", width=0, stretch=tk.NO)
        self.tree_employee.column("ID", anchor=tk.CENTER, width=50)
        self.tree_employee.column("ชื่อ", anchor=tk.W, width=120)
        self.tree_employee.column("ตำแหน่ง", anchor=tk.W, width=120)
        self.tree_employee.column("เบอร์โทร", anchor=tk.CENTER, width=100)
        self.tree_employee.column("เงินเดือน", anchor=tk.CENTER, width=100)
        
        self.tree_employee.heading("#0", text="", anchor=tk.W)
        self.tree_employee.heading("ID", text="ID", anchor=tk.CENTER)
        self.tree_employee.heading("ชื่อ", text="ชื่อพนักงาน", anchor=tk.W)
        self.tree_employee.heading("ตำแหน่ง", text="ตำแหน่ง", anchor=tk.W)
        self.tree_employee.heading("เบอร์โทร", text="เบอร์โทร", anchor=tk.CENTER)
        self.tree_employee.heading("เงินเดือน", text="เงินเดือน", anchor=tk.CENTER)
        
        self.tree_employee.pack(fill=tk.BOTH, expand=True)
        
        # ปุ่มลบพนักงาน
        btn_delete = tk.Button(
            list_frame,
            text="🗑️  ลบพนักงาน",
            bg=self.danger_color,
            fg="white",
            font=('Arial', 9, 'bold'),
            padx=10,
            pady=5,
            command=self.delete_employee,
            cursor="hand2"
        )
        btn_delete.pack(pady=5)
        
        self.refresh_employee_list()
    
    def add_employee(self):
        """เพิ่มพนักงาน"""
        try:
            name = self.entry_emp_name.get().strip()
            position = self.entry_emp_position.get().strip()
            phone = self.entry_emp_phone.get().strip()
            salary_str = self.entry_emp_salary.get().strip()
            
            # ใช้ logic เพิ่มพนักงาน
            employee = self.logic.add_employee(name, position, phone, salary_str)
            
            messagebox.showinfo("✅ สำเร็จ", f"เพิ่มพนักงาน {name} สำเร็จ!")
            self.clear_employee_form()
            self.refresh_employee_list()
            
        except ValueError as e:
            messagebox.showwarning("⚠️  เตือน", str(e))
        except Exception as e:
            messagebox.showerror("❌ ข้อผิดพลาด", str(e))
    
    def clear_employee_form(self):
        """ล้างฟอร์มพนักงาน"""
        self.entry_emp_name.delete(0, tk.END)
        self.entry_emp_position.delete(0, tk.END)
        self.entry_emp_phone.delete(0, tk.END)
        self.entry_emp_salary.delete(0, tk.END)
    
    def refresh_employee_list(self):
        """อัปเดตรายการพนักงาน"""
        for item in self.tree_employee.get_children():
            self.tree_employee.delete(item)
        
        for emp in self.logic.get_all_employees():
            self.tree_employee.insert(
                "",
                tk.END,
                values=(
                    emp['emp_id'],
                    emp['name'],
                    emp['position'],
                    emp['phone'],
                    f"{emp['salary']:.2f}"
                )
            )
    
    def delete_employee(self):
        """ลบพนักงาน"""
        selection = self.tree_employee.selection()
        if not selection:
            messagebox.showwarning("⚠️  เตือน", "กรุณาเลือกพนักงานที่ต้องการลบ")
            return
        
        item = selection[0]
        values = self.tree_employee.item(item)['values']
        emp_id = values[0]
        
        if messagebox.askyesno("ยืนยัน", "คุณแน่ใจหรือไม่ที่จะลบพนักงานนี้?"):
            # ใช้ logic ลบพนักงาน
            if self.logic.delete_employee(emp_id):
                emp = self.logic.find_employee(emp_id)
                emp_name = values[1]  # ชื่อพนักงาน
                messagebox.showinfo("✅ สำเร็จ", f"ลบพนักงาน {emp_name} สำเร็จ")
                self.refresh_employee_list()
            else:
                messagebox.showinfo("ℹ️  ข้อมูล", "ไม่พบพนักงานนี้ในระบบ")

def main():
    root = tk.Tk()
    app = JobQueueApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
