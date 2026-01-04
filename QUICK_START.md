# 🎯 Quick Start Guide - ตั้งค่า Autostart ในเพียง 2 ขั้นตอน

## 📌 ความสำคัญ

เมื่อตั้งค่า autostart แล้ว โปรแกรมจะ:
- ✅ เรียกใช้โดยอัตโนมัติเมื่อเปิด Windows
- ✅ เรียกใช้โดยอัตโนมัติเมื่อ Login
- ✅ บันทึกข้อมูลให้ JSON Database
- ✅ ไม่ต้องเปิดด้วยมือ

---

## 🚀 ตั้งค่าใน 2 ขั้นตอน

### ขั้นตอนที่ 1: ตรวจสอบ Python

กด `Windows + R` แล้วพิมพ์:
```
cmd
```

ในหน้าต่าง Command Prompt พิมพ์:
```
python --version
```

ถ้าแสดง version (เช่น Python 3.10.5) → ✅ พร้อมแล้ว

ถ้า "python is not recognized" → ❌ ต้องติดตั้ง Python ก่อน

---

### ขั้นตอนที่ 2: ติดตั้ง Autostart

#### 🟢 วิธีที่ 1: Batch (แนะนำ - ง่ายที่สุด)

1. ไปที่โฟลเดอร์:
   ```
   C:\Users\golft\Documents\GitHub\job-Q
   ```

2. คลิกขวาไฟล์ `install_autostart.bat`

3. เลือก **"Run as Administrator"**

4. คลิก **Yes** ถ้ามีป๊อปอัป

5. รอให้ข้อความ "✅ ตั้งค่าสำเร็จ!" ปรากฏ

6. กด **Enter** เพื่อปิด

✅ **เสร็จแล้ว!** โปรแกรมจะเรียกใช้โดยอัตโนมัติตอนเปิด Windows

---

#### 🔵 วิธีที่ 2: PowerShell

1. กด `Windows + X`

2. เลือก **"PowerShell (Admin)"** หรือ **"Terminal (Admin)"`

3. พิมพ์:
   ```powershell
   cd "C:\Users\golft\Documents\GitHub\job-Q"
   powershell -ExecutionPolicy Bypass -File install_autostart.ps1
   ```

4. กด Enter

5. รอให้ข้อความ "✅ ตั้งค่าสำเร็จ!" ปรากฏ

6. กด Enter เพื่อปิด

✅ **เสร็จแล้ว!**

---

## 📌 วิธีใช้งาน

### ✨ เรียกใช้โปรแกรมเท่านั้น (ไม่ต้อง Autostart)

Double-click ไฟล์:
```
start_gui.bat
```

หรือ Right-click:
```
start_gui.ps1 → Run with PowerShell
```

---

### 🔔 เปิดโปรแกรมโดยอัตโนมัติ

ตั้งค่า Autostart ตามขั้นตอนด้านบน ↑

---

## 🛑 ปิด Autostart

### วิธี 1: ใช้ Registry Editor (ง่าย)

1. กด `Windows + R`

2. พิมพ์ `regedit`

3. ไปที่:
   ```
   HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Run
   ```

4. หา `JobQueueSystem` → คลิกขวา → Delete

5. ยืนยันการลบ

✅ **ปิดแล้ว**

---

### วิธี 2: ใช้ Task Scheduler

1. กด `Windows + R` → พิมพ์ `taskmgr`

2. ไปที่ "Startup"

3. หา `JobQueueSystem` → Right-click → Disable

✅ **ปิดแล้ว**

---

## 📂 ไฟล์ Script

| ไฟล์ | วัตถุประสงค์ | วิธีใช้ |
|--|--|--|
| `start_gui.bat` | เรียกใช้ GUI | Double-click |
| `start_gui.ps1` | เรียกใช้ GUI | Right-click → Run |
| `start_gui_hidden.vbs` | เรียกใช้ (ซ่อน) | Double-click |
| `install_autostart.bat` | ตั้งค่า Autostart | Run as Admin |
| `install_autostart.ps1` | ตั้งค่า Autostart | Run as Admin |

---

## 🔍 ตรวจสอบสถานะ

### ไฟล์ log

หลังจากเปิด Windows ให้ตรวจสอบ:
```
C:\Users\golft\Documents\GitHub\job-Q\autostart_log.txt
```

ถ้ามีการบันทึก → ✅ Autostart ทำงาน

---

### ข้อมูล

ข้อมูลทั้งหมดจะบันทึกใน:
```
C:\Users\golft\Documents\GitHub\job-Q\job_queue_data.json
```

---

## 💡 Tips

1. **ต้องการให้เรียกใช้โดยไม่แสดง Command Prompt?**
   - ใช้ `start_gui_hidden.vbs` แทน

2. **ต้องการเปลี่ยนไฟล์ที่ Autostart?**
   - แก้ไข Registry หรือใช้ PowerShell script

3. **ต้องการ Log Autostart?**
   - ตรวจสอบ `autostart_log.txt`

4. **เปิดใช้งาน PowerShell Execution Policy:**
   ```powershell
   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
   ```

---

## 🎓 เกณฑ์ Autostart

✅ **ใช้ได้ทั้ง 4 วิธี:**

1. **Batch (.bat)** - ง่าย เร็ว
2. **PowerShell (.ps1)** - มีการควบคุมมาก
3. **VBS (.vbs)** - ซ่อน Command Prompt
4. **Task Scheduler** - ควบคุมได้แม่นยำ

---

## 📞 Help

**ปัญหา: ไม่ได้ตั้ง Autostart?**
- ✓ ตรวจสอบ Admin privileges
- ✓ ตรวจสอบ Python installation
- ✓ ลองรัน script ใหม่

**ปัญหา: Python not found?**
- ดาวน์โหลด Python จาก python.org
- ติดตั้งและเลือก "Add Python to PATH"

**ปัญหา: GUI ไม่เปิด?**
- ลองรัน `start_gui.bat` ด้วยมือ
- ตรวจสอบข้อมูลใน `job_queue_data.json`

---

**สร้างโดย**: Vocational Student  
**วันที่**: January 2026  
**เวอร์ชัน**: 1.0
