[Setup]
AppId={{9A3E5C12-7F4B-4D19-8E21-6C9B4F20A115}
AppName=Typing Tester
AppVersion=2.0
AppPublisher=Typing Tester
DefaultDirName={autopf}\Typing Tester
DefaultGroupName=Typing Tester
UninstallDisplayIcon={app}\Typing_Tester.exe
SetupIconFile=typing_tester.ico
OutputDir=installer_output
OutputBaseFilename=Typing_Tester_Setup
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
PrivilegesRequired=lowest

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "Create a &Desktop icon"; GroupDescription: "Additional icons:"; Flags: unchecked

[Files]
Source: "dist\Typing_Tester.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "typing_tester.ico"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\Typing Tester"; Filename: "{app}\Typing_Tester.exe"; IconFilename: "{app}\typing_tester.ico"
Name: "{group}\Uninstall Typing Tester"; Filename: "{uninstallexe}"
Name: "{autodesktop}\Typing Tester"; Filename: "{app}\Typing_Tester.exe"; IconFilename: "{app}\typing_tester.ico"; Tasks: desktopicon

[Run]
Filename: "{app}\Typing_Tester.exe"; Description: "Launch Typing Tester"; Flags: nowait postinstall skipifsilent
