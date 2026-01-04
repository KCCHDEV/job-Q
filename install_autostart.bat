@echo off
REM โปรแกรมจองคิวงาน - Auto Start Setup
REM Job Queue Booking System - Windows Startup Configuration

setlocal enabledelayedexpansion
chcp 65001 > nul

cls
echo.
echo ╔════════════════════════════════════════════════════════════╗
echo ║     ตั้งค่าให้โปรแกรมเรียกใช้เมื่อเปิด Windows             ║
echo ║  Windows Startup Configuration for Job Queue System      ║
echo ╚════════════════════════════════════════════════════════════╝
echo.

REM เปลี่ยนไปยังโฟลเดอร์ที่มีไฟล์โปรแกรม
cd /d "%~dp0"

REM ตั้งค่า Registry เพื่อให้ทำงานที่เวลา startup
REM เก็บ path ของ start_gui.bat

for %%I in (.) do set "FOLDER_PATH=%%~fI"
set "BAT_PATH=%FOLDER_PATH%\start_gui.bat"

echo.
echo 📁 โฟลเดอร์โปรแกรม: %FOLDER_PATH%
echo 📄 ไฟล์ Batch: %BAT_PATH%
echo.

REM ตรวจสอบความเป็นผู้ดูแลระบบ
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo ❌ ข้อผิดพลาด: ต้องใช้สิทธิ์ Administrator
    echo.
    echo วิธีแก้:
    echo 1. คลิกขวาไฟล์ install_autostart.bat
    echo 2. เลือก "Run as Administrator"
    echo.
    pause
    exit /b 1
)

echo.
echo ⚙️  กำลังตั้งค่า Windows Registry...
echo.

REM เพิ่มลงใน Registry Startup
reg add "HKCU\Software\Microsoft\Windows\CurrentVersion\Run" /v "JobQueueSystem" /t REG_SZ /d "%BAT_PATH%" /f

if %errorLevel% equ 0 (
    echo.
    echo ✅ ตั้งค่าสำเร็จ!
    echo.
    echo 🎯 แอปพลิเคชันจะเรียกใช้โดยอัตโนมัติเมื่อ:
    echo    - เปิด Windows
    echo    - ล็อกอินเข้าบัญชี User
    echo.
    echo 🛑 เพื่อปิดการทำงานอัตโนมัติ:
    echo    1. กด Windows + R
    echo    2. พิมพ์ "regedit" แล้วกด Enter
    echo    3. ไปที่ HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Run
    echo    4. ลบ "JobQueueSystem"
    echo.
) else (
    echo.
    echo ❌ เกิดข้อผิดพลาดในการตั้งค่า Registry
    echo.
)

pause
