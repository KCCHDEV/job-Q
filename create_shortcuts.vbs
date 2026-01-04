' โปรแกรมจองคิวงาน - Create Shortcut Script
' Job Queue Booking System - Shortcut Creator
' สร้าง Shortcut บนเดสก์ท็อป และ Startup Folder

Set objShell = CreateObject("WScript.Shell")
Set objFSO = CreateObject("Scripting.FileSystemObject")

' ได้ตำแหน่งของ script
strScriptPath = WScript.ScriptFullName
strScriptDir = objFSO.GetParentFolderName(strScriptPath)
strBatPath = strScriptDir & "\start_gui.bat"
strVbsPath = strScriptDir & "\start_gui_hidden.vbs"

' ได้ Desktop path
strDesktop = objShell.SpecialFolders("Desktop")

' ได้ Startup path
strStartupFolder = objShell.SpecialFolders("Startup")

' สร้าง shortcut บน Desktop
Set objShortcut = objShell.CreateShortcut(strDesktop & "\Job Queue System.lnk")
objShortcut.TargetPath = strBatPath
objShortcut.WorkingDirectory = strScriptDir
objShortcut.Description = "Job Queue Booking System"
objShortcut.IconLocation = "C:\Windows\System32\cmd.exe,0"
objShortcut.Save

' สร้าง shortcut ใน Startup Folder (autostart)
Set objStartupShortcut = objShell.CreateShortcut(strStartupFolder & "\Job Queue System.lnk")
objStartupShortcut.TargetPath = strVbsPath
objStartupShortcut.WorkingDirectory = strScriptDir
objStartupShortcut.Description = "Job Queue Booking System (Auto Start)"
objStartupShortcut.Save

' แสดงข้อความเสร็จ
MsgBox "✅ Shortcut สร้างเสร็จแล้ว!" & vbCrLf & vbCrLf & _
       "📌 บน Desktop: Job Queue System.lnk" & vbCrLf & _
       "📌 ใน Startup: Job Queue System.lnk" & vbCrLf & vbCrLf & _
       "Desktop shortcut สำหรับเรียกใช้ด้วยมือ" & vbCrLf & _
       "Startup shortcut สำหรับ Autostart", _
       0, "Job Queue System - Shortcut Creator"
