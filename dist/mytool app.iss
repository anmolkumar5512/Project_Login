[Setup]
AppName=Utility Program
AppVersion=1.0
DefaultDirName={pf}\UtilityProgram
DefaultGroupName=Utility Program
OutputDir=.
OutputBaseFilename=UtilityProgram_Installer
Compression=lzma
SolidCompression=yes
ArchitecturesInstallIn64BitMode=x64
DisableProgramGroupPage=no
UninstallDisplayIcon={app}\loginsinuppage.exe
SetupIconFile="C:\Users\ANMOL KUMAR\OneDrive\Desktop\my project python\dist\tool.ico"

[Files]
Source: "C:\Users\ANMOL KUMAR\OneDrive\Desktop\my project python\dist\loginsinuppage.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "C:\Users\ANMOL KUMAR\OneDrive\Desktop\my project python\dist\tasks.txt"; DestDir: "{app}"; Flags: ignoreversion
Source:"C:\Users\ANMOL KUMAR\OneDrive\Desktop\my project python\dist\users.xlsx"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\loginsinuppage"; Filename: "{app}\loginsinuppage.exe"
Name: "{userdesktop}\loginsinuppage"; Filename: "{app}\loginsinuppage.exe"; Tasks: desktopicon

[Tasks]
Name: "desktopicon"; Description: "Create a &desktop shortcut"; GroupDescription: "Additional icons:"; Flags: unchecked

[Run]
Filename: "{app}\loginsinuppage.exe"; Description: "Launch Utility Program"; Flags: nowait postinstall skipifsilent