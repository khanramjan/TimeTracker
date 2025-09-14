@echo off
echo Creating TimeTracker Installer

:: Create directories
mkdir "TimeTracker_Installer"
mkdir "TimeTracker_Installer\app"

:: Copy executable
copy "dist\TimeTracker.exe" "TimeTracker_Installer\app\"

:: Create README
echo Time Tracker Application > "TimeTracker_Installer\README.txt"
echo ======================== >> "TimeTracker_Installer\README.txt"
echo. >> "TimeTracker_Installer\README.txt"
echo This application helps you track time spent on different tasks. >> "TimeTracker_Installer\README.txt"
echo. >> "TimeTracker_Installer\README.txt"
echo Features: >> "TimeTracker_Installer\README.txt"
echo - Create and manage tasks >> "TimeTracker_Installer\README.txt"
echo - Track time spent on tasks >> "TimeTracker_Installer\README.txt"
echo - Reset timers as needed >> "TimeTracker_Installer\README.txt"
echo - View daily, weekly, and monthly statistics >> "TimeTracker_Installer\README.txt"
echo. >> "TimeTracker_Installer\README.txt"
echo Installation: >> "TimeTracker_Installer\README.txt"
echo Simply copy the app folder to your desired location and run TimeTracker.exe >> "TimeTracker_Installer\README.txt"

:: Create installer batch file
echo @echo off > "TimeTracker_Installer\Install.bat"
echo echo Installing TimeTracker... >> "TimeTracker_Installer\Install.bat"
echo. >> "TimeTracker_Installer\Install.bat"
echo :: Create desktop shortcut >> "TimeTracker_Installer\Install.bat"
echo echo Creating desktop shortcut... >> "TimeTracker_Installer\Install.bat"
echo powershell "$WshShell = New-Object -comObject WScript.Shell; $Shortcut = $WshShell.CreateShortcut([System.Environment]::GetFolderPath('Desktop') + '\TimeTracker.lnk'); $Shortcut.TargetPath = '%%~dp0app\TimeTracker.exe'; $Shortcut.Save()" >> "TimeTracker_Installer\Install.bat"
echo. >> "TimeTracker_Installer\Install.bat"
echo echo TimeTracker has been installed! >> "TimeTracker_Installer\Install.bat"
echo echo A shortcut has been created on your desktop. >> "TimeTracker_Installer\Install.bat"
echo pause >> "TimeTracker_Installer\Install.bat"

echo Installer created in the TimeTracker_Installer folder.
echo.