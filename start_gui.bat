@echo off
REM โปรแกรมจองคิวงาน - Auto Start Script
REM Job Queue Booking System - GUI Launcher

REM ตั้งค่า encoding เป็น UTF-8
chcp 65001 > nul

REM เปลี่ยนไปยังโฟลเดอร์ที่มีไฟล์โปรแกรม
cd /d "%~dp0"

REM เรียกใช้โปรแกรม GUI
echo.
echo ╔════════════════════════════════════════════╗
echo ║  กำลังเรียกใช้โปรแกรมจองคิวงาน...          ║
echo ║  Launching Job Queue Booking System...     ║
echo ╚════════════════════════════════════════════╝
echo.

python job_queue_gui.py

if errorlevel 1 (
    echo.
    echo ❌ เกิดข้อผิดพลาด (Error occurred)
    echo ⚠️  กรุณาตรวจสอบให้แน่ใจว่า Python ได้ติดตั้งแล้ว
    echo.
    pause
    exit /b 1
)

exit /b 0
