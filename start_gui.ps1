# โปรแกรมจองคิวงาน - PowerShell Auto Start Script
# Job Queue Booking System - PowerShell Launcher

Write-Host "`n"
Write-Host "╔════════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║  กำลังเรียกใช้โปรแกรมจองคิวงาน...          ║" -ForegroundColor Cyan
Write-Host "║  Launching Job Queue Booking System...     ║" -ForegroundColor Cyan
Write-Host "╚════════════════════════════════════════════╝" -ForegroundColor Cyan
Write-Host "`n"

# ได้ตำแหน่งของ script
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path

# เปลี่ยนไปยังโฟลเดอร์
Set-Location -Path $ScriptDir

Write-Host "📁 Working Directory: $ScriptDir" -ForegroundColor Yellow
Write-Host "`n"

try {
    # เรียกใช้ GUI
    Write-Host "⏳ เรียกใช้ job_queue_gui.py..." -ForegroundColor Green
    
    & python job_queue_gui.py
    
    if ($LASTEXITCODE -ne 0) {
        Write-Host "`n❌ เกิดข้อผิดพลาด (Error Code: $LASTEXITCODE)" -ForegroundColor Red
        Write-Host "⚠️  กรุณาตรวจสอบให้แน่ใจว่า Python ได้ติดตั้งแล้ว" -ForegroundColor Yellow
        Write-Host "`nกรุณากด Enter เพื่อปิดหน้าต่างนี้..." -ForegroundColor Magenta
        Read-Host
    }
}
catch {
    Write-Host "`n❌ ข้อผิดพลาด: $_" -ForegroundColor Red
    Write-Host "`nกรุณากด Enter เพื่อปิดหน้าต่างนี้..." -ForegroundColor Magenta
    Read-Host
    exit 1
}
