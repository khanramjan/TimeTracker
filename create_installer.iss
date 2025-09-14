; Inno Setup script for Time Tracker
[Setup]
AppName=Time Tracker
AppVersion=1.0
DefaultDirName={pf}\Time Tracker
DefaultGroupName=Time Tracker
OutputDir=TimeTracker_Installer
OutputBaseFilename=TimeTracker_Installer
SetupIconFile=timetracker_icon.ico
Compression=lzma
SolidCompression=yes

[Files]
Source: "dist\main.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "data\*"; DestDir: "{app}\data"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "timetracker_icon.ico"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\Time Tracker"; Filename: "{app}\main.exe"
Name: "{commondesktop}\Time Tracker"; Filename: "{app}\main.exe"; Tasks: desktopicon

[Tasks]
Name: "desktopicon"; Description: "Create a &desktop icon"; GroupDescription: "Additional icons:"

[Run]
Filename: "{app}\main.exe"; Description: "Launch Time Tracker"; Flags: nowait postinstall skipifsilent
