"""
โปรแกรมจองคิวงาน - Business Logic Layer (Job Queue Booking System - Logic)
แยก logic ออกจาก GUI เพื่อความสะอาดและง่ายต่อการดูแล
"""

import json
import os
from datetime import datetime


class JobQueueLogic:
    """คลาสสำหรับจัดการ logic ของระบบจองคิวงาน"""
    
    def __init__(self, data_file="job_queue_data.json"):
        """สร้างอินสแตนซ์ของระบบจองคิวงาน"""
        self.data_file = data_file
        self.job_queue = []
        self.job_id_counter = 1000
        self.employees = []
        self.employee_id_counter = 100
        
        # โหลดข้อมูลจากไฟล์
        self.load_from_json()
    
    # ========== JOB QUEUE METHODS ==========
    
    def add_job(self, customer_name, job_type, cost, duration, priority):
        """
        เพิ่มงานใหม่ลงในคิว
        
        Args:
            customer_name (str): ชื่อลูกค้า
            job_type (str): ประเภทงาน
            cost (float): ค่าบริการ
            duration (int): ระยะเวลา (นาที)
            priority (int): ความสำคัญ (1-5)
        
        Returns:
            dict: ข้อมูลงานที่สร้าง
        """
        # Validation
        if not customer_name or not customer_name.strip():
            raise ValueError("ชื่อลูกค้าต้องไม่ว่าง")
        if not job_type or not job_type.strip():
            raise ValueError("ประเภทงานต้องไม่ว่าง")
        
        # Convert and validate
        try:
            cost = float(cost)
            duration = int(duration)
            priority = int(priority)
        except ValueError:
            raise ValueError("ค่าบริการ, ระยะเวลา, และความสำคัญต้องเป็นตัวเลข")
        
        if cost < 0:
            raise ValueError("ค่าบริการต้องไม่เป็นลบ")
        if duration < 1:
            raise ValueError("ระยะเวลาต้องมากกว่า 0")
        
        # สร้างงาน
        new_job = {
            "job_id": self.job_id_counter,
            "customer_name": customer_name.strip(),
            "job_type": job_type.strip(),
            "cost": cost,
            "duration": duration,
            "priority": priority,
            "status": "รอดำเนินการ",
            "created_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        self.job_queue.append(new_job)
        self.job_id_counter += 1
        self.save_to_json()
        
        return new_job
    
    def get_all_jobs(self):
        """
        ดึงรายการงานทั้งหมด
        
        Returns:
            list: รายการงานทั้งหมด
        """
        return self.job_queue
    
    def find_job(self, job_id):
        """
        ค้นหางานตาม ID
        
        Args:
            job_id (int): ID ของงาน
        
        Returns:
            dict: ข้อมูลงาน หรือ None ถ้าไม่พบ
        """
        for job in self.job_queue:
            if job['job_id'] == int(job_id):
                return job
        return None
    
    def update_job_status(self, job_id, new_status):
        """
        อัปเดตสถานะของงาน
        
        Args:
            job_id (int): ID ของงาน
            new_status (str): สถานะใหม่
        
        Returns:
            dict: ข้อมูลงานที่อัปเดต หรือ None ถ้าไม่พบ
        """
        job = self.find_job(job_id)
        if job:
            old_status = job['status']
            job['status'] = new_status
            self.save_to_json()
            return {"old_status": old_status, "new_status": new_status, "job": job}
        return None
    
    def delete_job(self, job_id):
        """
        ลบงานออกจากคิว
        
        Args:
            job_id (int): ID ของงาน
        
        Returns:
            bool: True ถ้าลบสำเร็จ, False ถ้าไม่พบ
        """
        for i, job in enumerate(self.job_queue):
            if job['job_id'] == int(job_id):
                self.job_queue.pop(i)
                self.save_to_json()
                return True
        return False
    
    def get_statistics(self):
        """
        คำนวณสถิติของงาน
        
        Returns:
            dict: สถิติต่างๆ ของงาน
        """
        if not self.job_queue:
            return None
        
        pending = sum(1 for job in self.job_queue if job['status'] == "รอดำเนินการ")
        in_progress = sum(1 for job in self.job_queue if job['status'] == "กำลังดำเนินการ")
        completed = sum(1 for job in self.job_queue if job['status'] == "เสร็จสิ้น")
        cancelled = sum(1 for job in self.job_queue if job['status'] == "ยกเลิก")
        
        total_cost = sum(job['cost'] for job in self.job_queue)
        total_duration = sum(job['duration'] for job in self.job_queue)
        avg_cost = total_cost / len(self.job_queue)
        avg_duration = total_duration / len(self.job_queue)
        
        max_priority_job = max(self.job_queue, key=lambda x: x['priority'])
        
        return {
            "pending": pending,
            "in_progress": in_progress,
            "completed": completed,
            "cancelled": cancelled,
            "total": len(self.job_queue),
            "total_cost": total_cost,
            "avg_cost": avg_cost,
            "total_duration": total_duration,
            "avg_duration": avg_duration,
            "max_priority_job": max_priority_job,
            "updated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
    
    # ========== PRICE CALCULATOR METHODS ==========
    
    def calculate_price(self, base_price, discount_percent=0, tax_percent=7):
        """
        คำนวนราคาสุทธิพร้อมส่วนลดและภาษี
        
        Args:
            base_price (float): ราคาเบื้องต้น
            discount_percent (float): ส่วนลด (%)
            tax_percent (float): ภาษี (%)
        
        Returns:
            dict: ผลการคำนวนแบบละเอียด
        """
        # Convert and validate
        try:
            base_price = float(base_price)
            discount_percent = float(discount_percent)
            tax_percent = float(tax_percent)
        except ValueError:
            raise ValueError("ทั้งหมดต้องเป็นตัวเลข")
        
        if base_price < 0:
            raise ValueError("ราคาต้องไม่เป็นลบ")
        if discount_percent < 0:
            raise ValueError("ส่วนลดต้องไม่เป็นลบ")
        if tax_percent < 0:
            raise ValueError("ภาษีต้องไม่เป็นลบ")
        
        # คำนวน
        discount_amount = base_price * (discount_percent / 100)
        price_after_discount = base_price - discount_amount
        tax_amount = price_after_discount * (tax_percent / 100)
        total_price = price_after_discount + tax_amount
        
        return {
            "original_price": base_price,
            "discount_percent": discount_percent,
            "discount_amount": round(discount_amount, 2),
            "price_after_discount": round(price_after_discount, 2),
            "tax_percent": tax_percent,
            "tax_amount": round(tax_amount, 2),
            "total_price": round(total_price, 2),
            "savings": round(discount_amount, 2)
        }
    
    # ========== EMPLOYEE MANAGEMENT METHODS ==========
    
    def add_employee(self, name, position, phone, salary):
        """
        เพิ่มพนักงานใหม่
        
        Args:
            name (str): ชื่อพนักงาน
            position (str): ตำแหน่ง
            phone (str): เบอร์โทร
            salary (float): เงินเดือน
        
        Returns:
            dict: ข้อมูลพนักงานที่เพิ่ม
        """
        # Validation
        if not name or not name.strip():
            raise ValueError("ชื่อพนักงานต้องไม่ว่าง")
        if not position or not position.strip():
            raise ValueError("ตำแหน่งต้องไม่ว่าง")
        if not phone or not phone.strip():
            raise ValueError("เบอร์โทรต้องไม่ว่าง")
        
        # Convert and validate
        try:
            salary = float(salary)
        except ValueError:
            raise ValueError("เงินเดือนต้องเป็นตัวเลข")
        
        if salary < 0:
            raise ValueError("เงินเดือนต้องไม่เป็นลบ")
        
        employee = {
            "emp_id": self.employee_id_counter,
            "name": name.strip(),
            "position": position.strip(),
            "phone": phone.strip(),
            "salary": salary,
            "start_date": datetime.now().strftime("%Y-%m-%d")
        }
        
        self.employees.append(employee)
        self.employee_id_counter += 1
        self.save_to_json()
        
        return employee
    
    def get_all_employees(self):
        """
        ดึงรายการพนักงานทั้งหมด
        
        Returns:
            list: รายการพนักงานทั้งหมด
        """
        return self.employees
    
    def find_employee(self, emp_id):
        """
        ค้นหาพนักงานตาม ID
        
        Args:
            emp_id (int): ID ของพนักงาน
        
        Returns:
            dict: ข้อมูลพนักงาน หรือ None ถ้าไม่พบ
        """
        for emp in self.employees:
            if emp['emp_id'] == int(emp_id):
                return emp
        return None
    
    def delete_employee(self, emp_id):
        """
        ลบพนักงาน
        
        Args:
            emp_id (int): ID ของพนักงาน
        
        Returns:
            bool: True ถ้าลบสำเร็จ, False ถ้าไม่พบ
        """
        for i, emp in enumerate(self.employees):
            if emp['emp_id'] == int(emp_id):
                self.employees.pop(i)
                self.save_to_json()
                return True
        return False
    
    def get_employee_statistics(self):
        """
        คำนวณสถิติพนักงาน
        
        Returns:
            dict: สถิติพนักงาน
        """
        if not self.employees:
            return None
        
        total_employees = len(self.employees)
        total_salary = sum(emp['salary'] for emp in self.employees)
        avg_salary = total_salary / total_employees
        max_salary_emp = max(self.employees, key=lambda x: x['salary'])
        min_salary_emp = min(self.employees, key=lambda x: x['salary'])
        
        return {
            "total_employees": total_employees,
            "total_salary": round(total_salary, 2),
            "avg_salary": round(avg_salary, 2),
            "max_salary_emp": max_salary_emp,
            "min_salary_emp": min_salary_emp,
            "highest_salary": round(max_salary_emp['salary'], 2),
            "lowest_salary": round(min_salary_emp['salary'], 2)
        }
    
    # ========== DATA PERSISTENCE METHODS ==========
    
    def save_to_json(self):
        """
        บันทึกข้อมูลลงในไฟล์ JSON
        
        Raises:
            IOError: ถ้าไม่สามารถบันทึกไฟล์ได้
        """
        try:
            data = {
                "job_queue": self.job_queue,
                "job_id_counter": self.job_id_counter,
                "employees": self.employees,
                "employee_id_counter": self.employee_id_counter,
                "last_updated": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
                
        except Exception as e:
            raise IOError(f"ไม่สามารถบันทึกข้อมูล: {str(e)}")
    
    def load_from_json(self):
        """
        โหลดข้อมูลจากไฟล์ JSON
        ถ้าไฟล์ไม่มี จะสร้างไฟล์ใหม่
        
        Raises:
            IOError: ถ้าไม่สามารถโหลดไฟล์ได้
        """
        try:
            if os.path.exists(self.data_file):
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.job_queue = data.get("job_queue", [])
                    self.job_id_counter = data.get("job_id_counter", 1000)
                    self.employees = data.get("employees", [])
                    self.employee_id_counter = data.get("employee_id_counter", 100)
            else:
                # สร้างไฟล์ใหม่ถ้าไม่มี
                self.save_to_json()
                
        except Exception as e:
            raise IOError(f"ไม่สามารถโหลดข้อมูล: {str(e)}")
    
    def get_statistics_text(self):
        """
        ได้รับสถิติเป็นรูปแบบข้อความ (สำหรับแสดงผล)
        
        Returns:
            str: ข้อมูลสถิติในรูปแบบข้อความ
        """
        stats = self.get_statistics()
        
        if not stats:
            return "❌ ไม่มีคิวงานในระบบ"
        
        stats_text = f"""
╔══════════════════════════════════════════════════════════════╗
║                   📊 สถิติงาน (Job Statistics)              ║
╚══════════════════════════════════════════════════════════════╝

📈 สถิติจำนวนงาน:
├─ รอดำเนินการ (Pending):        {stats['pending']:>2} งาน
├─ กำลังดำเนินการ (In Progress): {stats['in_progress']:>2} งาน
├─ เสร็จสิ้น (Completed):        {stats['completed']:>2} งาน
├─ ยกเลิก (Cancelled):          {stats['cancelled']:>2} งาน
└─ รวมทั้งสิ้น (Total):          {stats['total']:>2} งาน

💰 สถิติค่าบริการ:
├─ รวมทั้งสิ้น:                  {stats['total_cost']:>10.2f} บาท
└─ ค่าเฉลี่ย:                    {stats['avg_cost']:>10.2f} บาท

⏱️  สถิติระยะเวลา:
├─ รวมทั้งสิ้น:                  {stats['total_duration']:>10} นาที
└─ ค่าเฉลี่ย:                    {stats['avg_duration']:>10.2f} นาที

⭐ งานความสำคัญสูงสุด:
├─ ID:                          {stats['max_priority_job']['job_id']}
├─ ชื่อลูกค้า:                   {stats['max_priority_job']['customer_name']}
├─ ประเภทงาน:                   {stats['max_priority_job']['job_type']}
├─ ค่าบริการ:                    {stats['max_priority_job']['cost']:.2f} บาท
├─ ระยะเวลา:                    {stats['max_priority_job']['duration']} นาที
├─ ความสำคัญ:                   {stats['max_priority_job']['priority']}/5
└─ สถานะ:                       {stats['max_priority_job']['status']}

╔══════════════════════════════════════════════════════════════╗
║                  📅 วันที่อัปเดต: {stats['updated_at']}                    ║
╚══════════════════════════════════════════════════════════════╝
"""
        return stats_text
    
    def get_price_calc_text(self, base_price, discount_percent=0, tax_percent=7):
        """
        ได้รับผลการคำนวนราคาเป็นรูปแบบข้อความ (สำหรับแสดงผล)
        
        Args:
            base_price (float): ราคาเบื้องต้น
            discount_percent (float): ส่วนลด (%)
            tax_percent (float): ภาษี (%)
        
        Returns:
            str: ผลการคำนวนในรูปแบบข้อความ
        """
        result = self.calculate_price(base_price, discount_percent, tax_percent)
        
        text = f"""
╔═════════════════════════════════════════╗
║        ผลการคำนวนราคา (Price Calc)     ║
╚═════════════════════════════════════════╝

📊 ข้อมูลอินพุท:
   ├─ ราคาปกติ (Original Price):    {result['original_price']:>12.2f} บาท
   ├─ ส่วนลด (%):                 {result['discount_percent']:>12.2f} %
   └─ ภาษีอากร (%):               {result['tax_percent']:>12.2f} %

💰 รายละเอียดคำนวน:
   ├─ ราคาปกติ:                    {result['original_price']:>12.2f} บาท
   ├─ ส่วนลด:                      {result['discount_amount']:>12.2f} บาท
   ├─ ราคาหลังลด:                   {result['price_after_discount']:>12.2f} บาท
   ├─ ภาษีอากร:                    {result['tax_amount']:>12.2f} บาท
   └─ ─────────────────────────────────

✅ ราคาสุทธิ (Total Price):       {result['total_price']:>12.2f} บาท ✨

╔═════════════════════════════════════════╗
║         สรุปการประหยัด (Savings)       ║
├─────────────────────────────────────────┤
│ ประหยัดจากส่วนลด:   {result['savings']:>15.2f} บาท
│ ราคาที่ต้องชำระ:     {result['total_price']:>15.2f} บาท
╚═════════════════════════════════════════╝
"""
        return text
