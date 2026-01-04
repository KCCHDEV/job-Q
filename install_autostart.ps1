# PowerShell Script สำหรับติดตั้ง Autostart
# Install Windows Autostart for Job Queue System

Write-Host "`n" 
Write-Host "╔════════════════════════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║     ตั้งค่าให้โปรแกรมเรียกใช้เมื่อเปิด Windows             ║" -ForegroundColor Cyan
Write-Host "║  Windows Startup Configuration for Job Queue System      ║" -ForegroundColor Cyan
Write-Host "╚════════════════════════════════════════════════════════════╝" -ForegroundColor Cyan
Write-Host "`n"

# ได้ตำแหน่งของ script
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$BatPath = Join-Path -Path $ScriptDir -ChildPath "start_gui.bat"

Write-Host "📁 โฟลเดอร์โปรแกรม: $ScriptDir" -ForegroundColor Yellow
Write-Host "📄 ไฟล์ Batch: $BatPath" -ForegroundColor Yellow
Write-Host "`n"

# ตรวจสอบความเป็นผู้ดูแลระบบ
$CurrentUser = [System.Security.Principal.WindowsIdentity]::GetCurrent()
$Principal = New-Object System.Security.Principal.WindowsPrincipal($CurrentUser)
$IsAdmin = $Principal.IsInRole([System.Security.Principal.WindowsBuiltInRole]::Administrator)

if (-not $IsAdmin) {
    Write-Host "❌ ข้อผิดพลาด: ต้องใช้สิทธิ์ Administrator" -ForegroundColor Red
    Write-Host "`nวิธีแก้:" -ForegroundColor Yellow
    Write-Host "1. คลิกขวาไฟล์ install_autostart.ps1" -ForegroundColor Cyan
    Write-Host "2. เลือก 'Run with PowerShell'" -ForegroundColor Cyan
    Write-Host "3. เลือก 'Run once'" -ForegroundColor Cyan
    Write-Host "`nหรือใช้ Command:" -ForegroundColor Yellow
    Write-Host "powershell -ExecutionPolicy Bypass -File install_autostart.ps1" -ForegroundColor Green
    Write-Host "`nกรุณากด Enter..." -ForegroundColor Magenta
    Read-Host
    exit 1
}

# ตรวจสอบว่าไฟล์ batch มีอยู่
if (-not (Test-Path -Path $BatPath)) {
    Write-Host "❌ ข้อผิดพลาด: ไม่พบไฟล์ start_gui.bat" -ForegroundColor Red
    Write-Host "📍 ตำแหน่งที่ค้นหา: $BatPath" -ForegroundColor Yellow
    Write-Host "`nกรุณากด Enter..." -ForegroundColor Magenta
    Read-Host
    exit 1
}

Write-Host "⚙️  กำลังตั้งค่า Windows Registry..." -ForegroundColor Cyan
Write-Host "`n"

try {
    # ตั้งค่า Registry Startup
    $RegPath = "HKCU:\Software\Microsoft\Windows\CurrentVersion\Run"
    $RegName = "JobQueueSystem"
    
    # เพิ่มค่าลงใน Registry
    Set-ItemProperty -Path $RegPath -Name $RegName -Value $BatPath -Force -ErrorAction Stop
    
    Write-Host "✅ ตั้งค่าสำเร็จ!" -ForegroundColor Green
    Write-Host "`n"
    Write-Host "🎯 แอปพลิเคชันจะเรียกใช้โดยอัตโนมัติเมื่อ:" -ForegroundColor Green
    Write-Host "   - เปิด Windows" -ForegroundColor Cyan
    Write-Host "   - ล็อกอินเข้าบัญชี User" -ForegroundColor Cyan
    Write-Host "`n"
    
    Write-Host "🛑 เพื่อปิดการทำงานอัตโนมัติ:" -ForegroundColor Yellow
    Write-Host "   วิธีที่ 1: ใช้ Command" -ForegroundColor Cyan
    Write-Host "   Remove-ItemProperty -Path 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Run' -Name 'JobQueueSystem' -Force" -ForegroundColor Green
    Write-Host "`n   วิธีที่ 2: ใช้ Registry Editor" -ForegroundColor Cyan
    Write-Host "   1. กด Windows + R" -ForegroundColor Green
    Write-Host "   2. พิมพ์ 'regedit' แล้วกด Enter" -ForegroundColor Green
    Write-Host "   3. ไปที่ HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Run" -ForegroundColor Green
    Write-Host "   4. ลบ 'JobQueueSystem'" -ForegroundColor Green
    Write-Host "`n"
    
    Write-Host "📝 Registry Entry ที่เพิ่มเข้าไป:" -ForegroundColor Cyan
    Write-Host "   Path: $RegPath" -ForegroundColor Gray
    Write-Host "   Name: $RegName" -ForegroundColor Gray
    Write-Host "   Value: $BatPath" -ForegroundColor Gray
    Write-Host "`n"
    
}
catch {
    Write-Host "❌ เกิดข้อผิดพลาดในการตั้งค่า Registry" -ForegroundColor Red
    Write-Host "ข้อผิดพลาด: $_" -ForegroundColor Yellow
    Write-Host "`n"
}

Write-Host "กรุณากด Enter เพื่อปิดหน้าต่างนี้..." -ForegroundColor Magenta
Read-Host
