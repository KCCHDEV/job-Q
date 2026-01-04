' โปรแกรมจองคิวงาน - VBS Launcher (Hidden Window)
' Job Queue Booking System - VBS Launcher
' This script runs the GUI without showing Command Prompt

Set objShell = CreateObject("WScript.Shell")
strBatPath = CreateObject("Scripting.FileSystemObject").GetParentFolderName(WScript.ScriptFullName) & "\start_gui.bat"

' รัน batch file โดยที่ไม่แสดง Command Prompt (hidden mode)
objShell.Run strBatPath, 0, False

' Optional: บันทึก log
Set objFSO = CreateObject("Scripting.FileSystemObject")
strLogFile = CreateObject("Scripting.FileSystemObject").GetParentFolderName(WScript.ScriptFullName) & "\autostart_log.txt"

Set objLog = objFSO.OpenTextFile(strLogFile, 8, True)
objLog.WriteLine "[" & Now & "] Job Queue System started"
objLog.Close
