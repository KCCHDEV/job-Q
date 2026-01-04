# 🆕 New Features Added - Version 1.1

## ✨ เพิ่มฟีเจอร์ใหม่ 2 อย่าง

### 1. 💰 **Price Calculator Tab** - คำนวนราคา

**ที่อยู่**: Tab ที่ 5 - "💰 คำนวนราคา"

**ฟังก์ชัน**:
- คำนวนราคาสุทธิ
- คำนวนส่วนลด (%)
- คำนวนภาษีอากร (%)
- แสดงผลสรุป

**ขั้นตอนการใช้**:
```
1. ป้อนราคาปกติ (บาท)
2. ป้อนส่วนลด (%)
3. ป้อนภาษีอากร (% - ค่าเริ่มต้น 7%)
4. คลิกปุ่ม "🧮 คำนวน"
5. ดูผลลัพธ์ที่แสดงออกมา
```

**ตัวอย่างการคำนวน**:
```
Input:
- ราคาปกติ: 1,000 บาท
- ส่วนลด: 10%
- ภาษีอากร: 7%

Process:
- ราคาปกติ: 1,000.00 บาท
- ส่วนลด (10%): -100.00 บาท
- ราคาหลังลด: 900.00 บาท
- ภาษีอากร (7%): 63.00 บาท

Output:
- ราคาสุทธิ: 963.00 บาท ✨
- ประหยัด: 100.00 บาท
```

**ผลลัพธ์ที่แสดง**:
- ข้อมูลอินพุท (input data)
- รายละเอียดการคำนวน (calculation details)
- ราคาสุทธิ (total price)
- สรุปการประหยัด (savings summary)

---

### 2. 👥 **Employee Management Tab** - จัดการพนักงาน

**ที่อยู่**: Tab ที่ 6 - "👥 พนักงาน"

**ฟังก์ชัน**:
- เพิ่มพนักงานใหม่
- ดูรายการพนักงานทั้งหมด
- ลบพนักงาน
- บันทึกข้อมูลพนักงานลง JSON

**ข้อมูลที่เก็บ**:
- ID พนักงาน (อัตโนมัติ)
- ชื่อพนักงาน
- ตำแหน่ง
- เบอร์โทร
- เงินเดือน
- วันที่เริ่มงาน

**ขั้นตอนการใช้ - เพิ่มพนักงาน**:
```
1. ป้อนชื่อพนักงาน
2. ป้อนตำแหน่ง (เช่น ช่างแอร์, พนักงานขาย)
3. ป้อนเบอร์โทร
4. ป้อนเงินเดือน
5. คลิก "✅ เพิ่มพนักงาน"
```

**ขั้นตอนการใช้ - ลบพนักงาน**:
```
1. คลิกเลือกพนักงาน (ในตาราง)
2. คลิก "🗑️ ลบพนักงาน"
3. ยืนยันการลบ
```

**ตัวอย่างข้อมูลพนักงาน**:
```json
{
  "emp_id": 100,
  "name": "สมชาย ผลศรี",
  "position": "ช่างซ่อมแอร์",
  "phone": "082-123-4567",
  "salary": 20000.00,
  "start_date": "2026-01-04"
}
```

---

## 📊 ข้อมูลที่เก็บใน JSON

### ไฟล์: job_queue_data.json

ตอนนี้เก็บข้อมูล 3 ส่วน:

```json
{
  "job_queue": [...],              // คิวงาน (เดิม)
  "job_id_counter": 1000,           // ID Counter (เดิม)
  "employees": [                    // ✨ NEW - พนักงาน
    {
      "emp_id": 100,
      "name": "...",
      "position": "...",
      "phone": "...",
      "salary": 0.00,
      "start_date": "..."
    }
  ],
  "employee_id_counter": 100,       // ✨ NEW - ID Counter
  "last_updated": "2026-01-04 10:30:45"
}
```

---

## 🎯 Tab Organization (6 Tabs)

| # | Icon | ชื่อ | ฟังก์ชัน |
|--|--|--|--|
| 1 | 📝 | จองคิวงาน | เพิ่มคิวงาน |
| 2 | 📊 | ดูรายการทั้งหมด | แสดงรายการงาน |
| 3 | 🔍 | ค้นหา/อัปเดต | ค้นหา อัปเดต ลบ |
| 4 | 📈 | สถิติ | สถิติงาน |
| 5 | 💰 | คำนวนราคา | ✨ **NEW** - คำนวน |
| 6 | 👥 | พนักงาน | ✨ **NEW** - จัดการพนักงาน |

---

## ✨ Features Enhancement

### Price Calculator Features
- ✅ คำนวนราคาสุทธิ
- ✅ คำนวนส่วนลด (จำนวนและเปอร์เซ็นต์)
- ✅ คำนวนภาษีอากร
- ✅ แสดงผลสรุปชัดเจน
- ✅ Formatted output
- ✅ Error validation

### Employee Management Features
- ✅ เพิ่มพนักงาน
- ✅ ลบพนักงาน
- ✅ ดูรายการพนักงาน
- ✅ เก็บข้อมูลใน JSON
- ✅ Auto ID generation
- ✅ Date tracking

---

## 🔄 Database Update

### ไฟล์ JSON เปลี่ยน

**เดิม** (v1.0):
```json
{
  "job_queue": [...],
  "job_id_counter": 1000,
  "last_updated": "..."
}
```

**ใหม่** (v1.1):
```json
{
  "job_queue": [...],
  "job_id_counter": 1000,
  "employees": [...],              // ✨ NEW
  "employee_id_counter": 100,      // ✨ NEW
  "last_updated": "..."
}
```

---

## 💡 Usage Examples

### ตัวอย่าง 1: Price Calculator

```
Input:
- ราคา: 10,000 บาท
- ส่วนลด: 15%
- ภาษี: 7%

Output:
- ส่วนลด: 1,500 บาท
- ราคาหลังลด: 8,500 บาท
- ภาษี: 595 บาท
- ราคาสุทธิ: 9,095 บาท
```

### ตัวอย่าง 2: Employee Management

```
พนักงาน 1:
- ID: 100
- ชื่อ: สมชาย ผลศรี
- ตำแหน่ง: ช่างซ่อมแอร์
- เบอร์: 082-123-4567
- เงินเดือน: 20,000 บาท

พนักงาน 2:
- ID: 101
- ชื่อ: สมหญิง พลประเสริฐ
- ตำแหน่ง: พนักงานขาย
- เบอร์: 081-987-6543
- เงินเดือน: 18,000 บาท
```

---

## ✅ Validation & Error Handling

### Price Calculator
- ✅ ตรวจสอบราคา >= 0
- ✅ ตรวจสอบ % เป็นตัวเลข
- ✅ Error message ชัดเจน
- ✅ Re-calculate หลายครั้งได้

### Employee Management
- ✅ ตรวจสอบชื่อ (ต้องไม่ว่าง)
- ✅ ตรวจสอบตำแหน่ง (ต้องไม่ว่าง)
- ✅ ตรวจสอบเบอร์โทร (ต้องไม่ว่าง)
- ✅ ตรวจสอบเงินเดือน (ต้องเป็นตัวเลข)
- ✅ ยืนยันการลบ

---

## 📱 UI Components

### Price Calculator
- Entry: ราคา, ส่วนลด (%), ภาษี (%)
- Button: คำนวน
- Text Display: ผลลัพธ์ที่จัดรูปแบบ

### Employee Management
- Forms: ชื่อ, ตำแหน่ง, เบอร์, เงินเดือน
- Buttons: เพิ่มพนักงาน, ล้างข้อมูล, รีเฟรช, ลบ
- Table (Treeview): แสดงรายการพนักงาน

---

## 🎓 Learning Points

### ฟีเจอร์ใหม่ที่เรียน
- ✅ Math calculations (คำนวนเศษส่วน)
- ✅ String formatting (แสดงผลสวย)
- ✅ Database schema expansion (เพิ่ม fields)
- ✅ Treeview manipulation (Add/Remove rows)
- ✅ Form input validation (ตรวจสอบข้อมูล)

---

## 🚀 Getting Started

### เปิดโปรแกรม
```bash
python job_queue_gui.py
```

### Tab ใหม่
1. คลิก "💰 คำนวนราคา" → ใช้ Price Calculator
2. คลิก "👥 พนักงาน" → จัดการพนักงาน

### ข้อมูลจะบันทึก
- Automatically เมื่อบันทึกข้อมูล
- ใน `job_queue_data.json`

---

## 📊 Version Comparison

| Feature | v1.0 | v1.1 |
|--|--|--|
| Job Queue | ✅ | ✅ |
| Database | ✅ | ✅ |
| Auto Start | ✅ | ✅ |
| Price Calculator | ❌ | ✅ **NEW** |
| Employee Mgmt | ❌ | ✅ **NEW** |
| Tabs | 4 | 6 |
| Data Fields | 8 | 14+ |

---

## 🎉 Summary

**เพิ่มมาแล้ว:**
- ✅ Price Calculator Tab (คำนวนราคา)
- ✅ Employee Management Tab (จัดการพนักงาน)
- ✅ JSON Database support สำหรับพนักงาน
- ✅ Complete input validation
- ✅ Beautiful UI

**ยังคงมี:**
- ✅ Job Queue Management
- ✅ Auto Start
- ✅ Statistics
- ✅ JSON Database

---

**Version**: 1.1 (Enhanced)  
**Date**: January 4, 2026  
**Status**: ✅ **READY TO USE**

---

## 🔔 Next Usage

```
1. เปิดโปรแกรม: python job_queue_gui.py
2. ไปที่ Tab: "💰 คำนวนราคา"
3. ป้อนข้อมูล และคลิก "🧮 คำนวน"
4. ไปที่ Tab: "👥 พนักงาน"
5. เพิ่มพนักงานใหม่
6. ดูข้อมูลใน job_queue_data.json
```

Happy Coding! ✨
