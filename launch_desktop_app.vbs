Set fso = CreateObject("Scripting.FileSystemObject")
Set WshShell = CreateObject("WScript.Shell")

baseDir = fso.GetParentFolderName(WScript.ScriptFullName)
WshShell.CurrentDirectory = baseDir

pyw = ""
candidates = Array( _
    WshShell.ExpandEnvironmentStrings("%LOCALAPPDATA%") & "\Programs\Python\Python311\pythonw.exe", _
    WshShell.ExpandEnvironmentStrings("%LOCALAPPDATA%") & "\Programs\Python\Python312\pythonw.exe", _
    WshShell.ExpandEnvironmentStrings("%LOCALAPPDATA%") & "\Programs\Python\Python313\pythonw.exe", _
    "C:\Program Files\Python311\pythonw.exe", _
    "C:\Program Files\Python312\pythonw.exe" _
)

For Each p In candidates
    If fso.FileExists(p) Then
        pyw = p
        Exit For
    End If
Next

If pyw = "" Then
    pyw = "pythonw.exe"
End If

WshShell.Run """" & pyw & """ """ & baseDir & "\dashboard.py""", 0, False
