"""
โปรแกรมจองคิวงาน (Job Queue Booking System)
ระบบจองคิวงานอัตโนมัติสำหรับการให้บริการ
"""

# ตัวแปรเก็บข้อมูลคิวงาน
job_queue = []
job_id_counter = 1000

def display_main_menu():
    """แสดงเมนูหลักของโปรแกรม"""
    print("\n" + "="*50)
    print("       ระบบจองคิวงาน (Job Queue System)")
    print("="*50)
    print("1. จองคิวงานใหม่ (Book New Job)")
    print("2. ดูรายการคิวงานทั้งหมด (View All Jobs)")
    print("3. ค้นหาคิวงาน (Search Job)")
    print("4. อัปเดตสถานะงาน (Update Job Status)")
    print("5. ลบคิวงาน (Cancel Job)")
    print("6. สถิติงาน (Job Statistics)")
    print("7. ออกจากโปรแกรม (Exit)")
    print("="*50)

def display_job_status_menu():
    """แสดงเมนูการเลือกสถานะงาน"""
    print("\n--- เลือกสถานะงาน (Select Job Status) ---")
    print("1. รอดำเนินการ (Pending)")
    print("2. กำลังดำเนินการ (In Progress)")
    print("3. เสร็จสิ้น (Completed)")
    print("4. ยกเลิก (Cancelled)")

def get_valid_integer(prompt, min_val=None, max_val=None):
    """รับค่าจำนวนเต็มที่ถูกต้องจากผู้ใช้"""
    while True:
        try:
            value = int(input(prompt))
            if min_val is not None and value < min_val:
                print(f"⚠️  กรุณาใส่ตัวเลขไม่น้อยกว่า {min_val}")
                continue
            if max_val is not None and value > max_val:
                print(f"⚠️  กรุณาใส่ตัวเลขไม่เกิน {max_val}")
                continue
            return value
        except ValueError:
            print("⚠️  ผิดพลาด! กรุณาใส่ตัวเลข")

def get_valid_float(prompt, min_val=0.0):
    """รับค่าทศนิยมที่ถูกต้องจากผู้ใช้"""
    while True:
        try:
            value = float(input(prompt))
            if value < min_val:
                print(f"⚠️  กรุณาใส่ตัวเลขไม่น้อยกว่า {min_val}")
                continue
            return value
        except ValueError:
            print("⚠️  ผิดพลาด! กรุณาใส่ตัวเลข")

def book_new_job():
    """จองคิวงานใหม่"""
    global job_id_counter
    
    print("\n" + "-"*50)
    print("           จองคิวงานใหม่")
    print("-"*50)
    
    # รับข้อมูลจากผู้ใช้
    customer_name = input("ชื่อลูกค้า (Customer Name): ").strip()
    if not customer_name:
        print("⚠️  ชื่อลูกค้าต้องไม่ว่าง!")
        return
    
    job_type = input("ประเภทงาน (Job Type): ").strip()
    if not job_type:
        print("⚠️  ประเภทงานต้องไม่ว่าง!")
        return
    
    job_cost = get_valid_float("ค่าบริการ (Cost in Baht): ")
    duration = get_valid_integer("ระยะเวลา (Duration in minutes): ", min_val=1)
    priority = get_valid_integer("ความสำคัญ 1-5 (Priority 1-5): ", min_val=1, max_val=5)
    
    # สร้างอ็อบเจ็กต์งาน
    new_job = {
        "job_id": job_id_counter,
        "customer_name": customer_name,
        "job_type": job_type,
        "cost": job_cost,
        "duration": duration,
        "priority": priority,
        "status": "รอดำเนินการ"
    }
    
    job_queue.append(new_job)
    job_id_counter += 1
    
    print("\n✅ จองคิวงานสำเร็จ!")
    print(f"   ID งาน: {new_job['job_id']}")
    print(f"   สถานะ: {new_job['status']}")

def display_all_jobs():
    """แสดงรายการคิวงานทั้งหมด"""
    if not job_queue:
        print("\n❌ ไม่มีคิวงานในระบบ")
        return
    
    print("\n" + "-"*100)
    print("                            รายการคิวงานทั้งหมด (All Jobs List)")
    print("-"*100)
    
    # แสดงหัวตาราง
    print(f"{'ID':<8} {'ชื่อ':<15} {'ประเภท':<15} {'ค่าบริการ':<10} {'ระยะเวลา':<10} {'ความสำคัญ':<8} {'สถานะ':<15}")
    print("-"*100)
    
    # แสดงรายการงาน
    for job in job_queue:
        print(f"{job['job_id']:<8} {job['customer_name']:<15} {job['job_type']:<15} "
              f"{job['cost']:<10.2f} {job['duration']:<10} {job['priority']:<8} {job['status']:<15}")
    
    print("-"*100)
    print(f"รวมทั้งสิ้น: {len(job_queue)} งาน")

def search_job():
    """ค้นหาคิวงานตามเกณฑ์ต่าง ๆ"""
    print("\n" + "-"*50)
    print("           ค้นหาคิวงาน")
    print("-"*50)
    print("1. ค้นหาตาม ID")
    print("2. ค้นหาตามชื่อลูกค้า")
    print("3. ค้นหาตามสถานะ")
    
    choice = get_valid_integer("เลือกวิธีค้นหา: ", min_val=1, max_val=3)
    
    results = []
    
    if choice == 1:
        job_id = get_valid_integer("ใส่ ID งาน: ")
        for job in job_queue:
            if job['job_id'] == job_id:
                results.append(job)
    
    elif choice == 2:
        name = input("ใส่ชื่อลูกค้า: ").strip()
        for job in job_queue:
            if name.lower() in job['customer_name'].lower():
                results.append(job)
    
    elif choice == 3:
        print("\nเลือกสถานะ:")
        print("1. รอดำเนินการ")
        print("2. กำลังดำเนินการ")
        print("3. เสร็จสิ้น")
        print("4. ยกเลิก")
        
        status_choice = get_valid_integer("เลือกสถานะ: ", min_val=1, max_val=4)
        
        status_map = {
            1: "รอดำเนินการ",
            2: "กำลังดำเนินการ",
            3: "เสร็จสิ้น",
            4: "ยกเลิก"
        }
        
        search_status = status_map[status_choice]
        for job in job_queue:
            if job['status'] == search_status:
                results.append(job)
    
    # แสดงผลการค้นหา
    if results:
        print("\n✅ พบ " + str(len(results)) + " งาน:")
        print("-"*100)
        print(f"{'ID':<8} {'ชื่อ':<15} {'ประเภท':<15} {'ค่าบริการ':<10} {'ระยะเวลา':<10} {'ความสำคัญ':<8} {'สถานะ':<15}")
        print("-"*100)
        
        for job in results:
            print(f"{job['job_id']:<8} {job['customer_name']:<15} {job['job_type']:<15} "
                  f"{job['cost']:<10.2f} {job['duration']:<10} {job['priority']:<8} {job['status']:<15}")
        
        print("-"*100)
    else:
        print("\n❌ ไม่พบคิวงานที่ตรงกับเกณฑ์")

def update_job_status():
    """อัปเดตสถานะงาน"""
    if not job_queue:
        print("\n❌ ไม่มีคิวงานในระบบ")
        return
    
    print("\n" + "-"*50)
    print("           อัปเดตสถานะงาน")
    print("-"*50)
    
    display_all_jobs()
    
    job_id = get_valid_integer("\nใส่ ID งานที่ต้องการอัปเดต: ")
    
    job_found = False
    for job in job_queue:
        if job['job_id'] == job_id:
            job_found = True
            print(f"\nงานปัจจุบัน: {job['customer_name']} ({job['job_type']})")
            print(f"สถานะปัจจุบัน: {job['status']}")
            
            display_job_status_menu()
            
            status_choice = get_valid_integer("เลือกสถานะใหม่: ", min_val=1, max_val=4)
            
            status_map = {
                1: "รอดำเนินการ",
                2: "กำลังดำเนินการ",
                3: "เสร็จสิ้น",
                4: "ยกเลิก"
            }
            
            job['status'] = status_map[status_choice]
            print(f"\n✅ อัปเดตสถานะเป็น: {job['status']}")
            break
    
    if not job_found:
        print("\n❌ ไม่พบ ID งานนี้ในระบบ")

def cancel_job():
    """ลบคิวงาน"""
    if not job_queue:
        print("\n❌ ไม่มีคิวงานในระบบ")
        return
    
    print("\n" + "-"*50)
    print("           ลบคิวงาน")
    print("-"*50)
    
    display_all_jobs()
    
    job_id = get_valid_integer("\nใส่ ID งานที่ต้องการลบ: ")
    
    for i in range(len(job_queue)):
        if job_queue[i]['job_id'] == job_id:
            deleted_job = job_queue.pop(i)
            print(f"\n✅ ลบคิวงาน ID {deleted_job['job_id']} สำเร็จ")
            return
    
    print("\n❌ ไม่พบ ID งานนี้ในระบบ")

def job_statistics():
    """แสดงสถิติงาน"""
    if not job_queue:
        print("\n❌ ไม่มีคิวงานในระบบ")
        return
    
    print("\n" + "="*50)
    print("              สถิติงาน (Job Statistics)")
    print("="*50)
    
    # นับจำนวนตามสถานะ
    pending = 0
    in_progress = 0
    completed = 0
    cancelled = 0
    
    total_cost = 0.0
    total_duration = 0
    
    # ใช้ nested loop เพื่อวนซ้ำและคำนวณ
    for i in range(len(job_queue)):
        job = job_queue[i]
        
        # นับตามสถานะ
        if job['status'] == "รอดำเนินการ":
            pending += 1
        elif job['status'] == "กำลังดำเนินการ":
            in_progress += 1
        elif job['status'] == "เสร็จสิ้น":
            completed += 1
        elif job['status'] == "ยกเลิก":
            cancelled += 1
        
        # รวมค่าบริการและระยะเวลา
        total_cost += job['cost']
        total_duration += job['duration']
    
    # คำนวณค่าเฉลี่ย
    avg_cost = total_cost / len(job_queue) if job_queue else 0
    avg_duration = total_duration / len(job_queue) if job_queue else 0
    
    # แสดงสถิติ
    print(f"\n📊 สถิติจำนวนงาน:")
    print(f"   รอดำเนินการ: {pending}")
    print(f"   กำลังดำเนินการ: {in_progress}")
    print(f"   เสร็จสิ้น: {completed}")
    print(f"   ยกเลิก: {cancelled}")
    print(f"   รวมทั้งสิ้น: {len(job_queue)}")
    
    print(f"\n💰 สถิติค่าบริการ:")
    print(f"   รวมทั้งสิ้น: {total_cost:.2f} บาท")
    print(f"   ค่าเฉลี่ย: {avg_cost:.2f} บาท")
    
    print(f"\n⏱️  สถิติระยะเวลา:")
    print(f"   รวมทั้งสิ้น: {total_duration} นาที")
    print(f"   ค่าเฉลี่ย: {avg_duration:.2f} นาที")
    
    # หางานความสำคัญสูงสุด
    print(f"\n⭐ งานความสำคัญสูงสุด:")
    max_priority_job = None
    max_priority = 0
    
    for job in job_queue:
        if job['priority'] > max_priority:
            max_priority = job['priority']
            max_priority_job = job
    
    if max_priority_job:
        print(f"   {max_priority_job['customer_name']} - {max_priority_job['job_type']} (ความสำคัญ: {max_priority})")
    
    print("="*50)

def main():
    """ฟังก์ชันหลักของโปรแกรม"""
    while True:
        display_main_menu()
        
        choice = get_valid_integer("เลือกเมนู (1-7): ", min_val=1, max_val=7)
        
        if choice == 1:
            book_new_job()
        
        elif choice == 2:
            display_all_jobs()
        
        elif choice == 3:
            search_job()
        
        elif choice == 4:
            update_job_status()
        
        elif choice == 5:
            cancel_job()
        
        elif choice == 6:
            job_statistics()
        
        elif choice == 7:
            print("\n" + "="*50)
            print("     ขอบคุณที่ใช้ระบบจองคิวงาน (Thank you!)")
            print("="*50 + "\n")
            break

if __name__ == "__main__":
    main()
