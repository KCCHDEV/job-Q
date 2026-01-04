# 🚀 Auto Start Scripts - คู่มือการใช้งาน

## 📋 ภาพรวม

มี 4 ไฟล์ script สำหรับการเรียกใช้งานและตั้งค่า autostart:

| ไฟล์ | ประเภท | คำอธิบาย | วิธีใช้ |
|--|--|--|--|
| `start_gui.bat` | Batch | เรียกใช้ GUI | Double-click |
| `start_gui.ps1` | PowerShell | เรียกใช้ GUI | Right-click → Run with PowerShell |
| `install_autostart.bat` | Batch | ตั้งค่า autostart | Run as Administrator |
| `install_autostart.ps1` | PowerShell | ตั้งค่า autostart | Run with PowerShell (Admin) |

---

## ⚡ วิธีการใช้ทั่วไป

### 🟢 วิธี 1: ใช้ Batch (.bat) - ง่ายที่สุด

#### 1.1 เรียกใช้โปรแกรม
```
ไฟล์: start_gui.bat
วิธี: Double-click ไฟล์นี้
ผลลัพธ์: เปิดหน้าต่าง Command Prompt แล้วเรียกใช้ GUI
```

#### 1.2 ตั้งค่า Autostart
```
ไฟล์: install_autostart.bat
วิธี: 
  1. คลิกขวาไฟล์
  2. เลือก "Run as Administrator"
  3. รอให้ตั้งค่าเสร็จ
  
ผลลัพธ์: โปรแกรมจะเรียกใช้โดยอัตโนมัติตอนเปิด Windows
```

---

### 🔵 วิธี 2: ใช้ PowerShell (.ps1) - มีคุณสมบัติมากกว่า

#### 2.1 เรียกใช้โปรแกรม
```powershell
ไฟล์: start_gui.ps1
วิธี: 
  1. คลิกขวาไฟล์
  2. เลือก "Run with PowerShell"
  3. เลือก "Run once" (ถ้ามีป๊อปอัป)

หรือใช้ Command:
  powershell -ExecutionPolicy Bypass -File start_gui.ps1
```

#### 2.2 ตั้งค่า Autostart
```powershell
ไฟล์: install_autostart.ps1
วิธี:
  1. เปิด PowerShell as Administrator
  2. วิ่ง Command:
     powershell -ExecutionPolicy Bypass -File install_autostart.ps1

หรือ:
  1. คลิกขวาไฟล์
  2. เลือก "Run with PowerShell"
  3. เลือก "Run once"
```

---

## 🎯 ขั้นตอนการตั้งค่า Autostart แบบละเอียด

### วิธี A: ใช้ Batch Script

**ขั้นตอน:**
1. เปิด File Explorer ไปที่โฟลเดอร์โปรแกรม:
   ```
   C:\Users\golft\Documents\GitHub\job-Q
   ```

2. คลิกขวาไฟล์ `install_autostart.bat`

3. เลือก "Run as Administrator"

4. ทำให้เสร็จโดยการกด Enter

5. ตรวจสอบว่าตั้งค่าสำเร็จแล้ว (จะมีข้อความ ✅)

---

### วิธี B: ใช้ PowerShell Script

**ขั้นตอน:**
1. กด `Windows + X` เลือก "PowerShell (Admin)" หรือ "Terminal (Admin)"

2. ไปที่โฟลเดอร์:
   ```powershell
   cd "C:\Users\golft\Documents\GitHub\job-Q"
   ```

3. รันคำสั่ง:
   ```powershell
   powershell -ExecutionPolicy Bypass -File install_autostart.ps1
   ```

4. ยืนยันการตั้งค่า

5. ตรวจสอบว่าตั้งค่าสำเร็จแล้ว (จะมีข้อความ ✅)

---

## 📍 วิธีตรวจสอบการตั้งค่า Autostart

### ตรวจสอบใน Registry

1. กด `Windows + R`

2. พิมพ์ `regedit` แล้วกด Enter

3. ไปที่:
   ```
   HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Run
   ```

4. ตรวจสอบว่ามี Entry ชื่อ `JobQueueSystem` อยู่

5. ค่าควรเป็น:
   ```
   C:\Users\golft\Documents\GitHub\job-Q\start_gui.bat
   ```

---

## 🛑 วิธีปิดการ Autostart

### วิธี 1: ใช้ Registry Editor

1. กด `Windows + R` → พิมพ์ `regedit`

2. ไปที่:
   ```
   HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Run
   ```

3. คลิกขวา `JobQueueSystem` → เลือก `Delete`

4. ยืนยันการลบ

---

### วิธี 2: ใช้ PowerShell (Admin)

รันคำสั่ง:
```powershell
Remove-ItemProperty -Path 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Run' -Name 'JobQueueSystem' -Force
```

---

### วิธี 3: ใช้ Task Scheduler

1. กด `Windows + R` → พิมพ์ `taskmgr`

2. ไปที่แท็บ "Startup"

3. หา `JobQueueSystem`

4. คลิกขวา → เลือก "Disable"

---

## ⚠️ การแก้ปัญหา (Troubleshooting)

### ❌ ปัญหา: ไฟล์ .bat ไม่รัน

**วิธีแก้:**
- ตรวจสอบว่า Python ได้ติดตั้งแล้ว
- ตรวจสอบ path ของ Python
- ลองใช้ PowerShell script แทน

---

### ❌ ปัญหา: Autostart ไม่ทำงาน

**วิธีแก้:**
1. ตรวจสอบในตัวจัดการงาน Registry
2. ตรวจสอบว่า User account ถูกต้อง
3. ลองรัน script ใหม่อีกครั้ง
4. Restart Windows

---

### ❌ ปัญหา: "Access Denied"

**วิธีแก้:**
- ต้องรัน as Administrator
- Right-click → "Run as Administrator"

---

### ❌ ปัญหา: "Python not found"

**วิธีแก้:**
```powershell
# ตรวจสอบว่า Python ติดตั้งแล้ว
python --version

# ถ้ายังไม่ติดตั้ง ดาวน์โหลดจาก python.org
# ตรวจสอบให้เลือก "Add Python to PATH" ระหว่างการติดตั้ง
```

---

## 📊 ไฟล์ที่สร้าง

```
job-Q/
├── job_queue_system.py       # CLI Version
├── job_queue_gui.py          # GUI Version
├── job_queue_data.json       # Database (auto-created)
├── start_gui.bat             # ✨ Batch launcher
├── start_gui.ps1             # ✨ PowerShell launcher
├── install_autostart.bat     # ✨ Batch autostart installer
├── install_autostart.ps1     # ✨ PowerShell autostart installer
├── README.md                 # Documentation (CLI)
├── GUI_GUIDE.md             # Documentation (GUI)
└── AUTOSTART_GUIDE.md       # This file
```

---

## 🔧 Technical Details

### Registry Path
```
HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Run
```

### Data เก็บอยู่ที่
```
C:\Users\golft\Documents\GitHub\job-Q\job_queue_data.json
```

### Autostart Behavior
- ทำงานเมื่อ User login
- ทำงานทุกครั้งที่เปิด Windows
- สามารถปิดได้ใน Registry หรือ Task Scheduler

---

## 💡 Tips

1. **วิธี Quick Start**: Double-click `start_gui.bat`

2. **วิธี Auto Boot**: รัน `install_autostart.bat` as Admin

3. **Hidden Window Mode**: แก้ไขไฟล์ batch เพื่อใช้ VBS wrapper

4. **Logging**: เพิ่ม `> log.txt 2>&1` ที่ท้ายคำสั่ง python

---

## 📞 Support

หากมีปัญหาในการตั้งค่า autostart:

1. ตรวจสอบ Python installation
2. ตรวจสอบ Admin permissions
3. ตรวจสอบ Registry entries
4. ลองรัน script ใหม่อีกครั้ง

---

**สร้างโดย**: Vocational Student  
**วันที่**: January 2026  
**เวอร์ชัน**: 1.0 (Auto Start Scripts)
