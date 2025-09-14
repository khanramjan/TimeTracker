@echo off 
echo Installing TimeTracker... 
 
:: Create desktop shortcut 
echo Creating desktop shortcut... 
powershell "$WshShell = New-Object -comObject WScript.Shell; $Shortcut = $WshShell.CreateShortcut([System.Environment]::GetFolderPath('Desktop') + '\TimeTracker.lnk'); $Shortcut.TargetPath = '%~dp0app\TimeTracker.exe'; $Shortcut.Save()" 
 
echo TimeTracker has been installed! 
echo A shortcut has been created on your desktop. 
pause 
