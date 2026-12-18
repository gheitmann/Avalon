# Distribution

`Avalon-1.5.3.2-MP139.mpe1` - MediaPortal 1.39 port of the Avalon skin (x86 and x64). 2050 files: skin, fonts, languages, AvalonEditor/SkinTranslations/WebBrowser (AnyCPU), Avalon.xml config. SHA-256 in the `.sha256` sidecar.

1.5.3.2 installs `WebBrowser.dll` to `%Plugins%\windows` and rebuilds `Interop.SHDocVw.dll` as AnyCPU, so the bundled WebBrowser window (16002) loads in the x64 and x86 client.

1.5.3.1 changes two ShowTimes skin files (hidden menu button 2 shows the current facade layout name via `#ShowTimes.View`, details star rating value uses `#st_rating`); it requires ShowTimes 1.5.11 for the new property.

Installer fix (same version, repackaged): the upstream section list contained a Tree View Selector that named plugin groups no longer shipped in the package (`FanartHandler`, `InfoService`, ...), so `MpeCore.Classes.SectionPanel.TreeViewSelector.SetValues()` threw a `NullReferenceException` on install. The sections are now Welcome Screen / Install Section (`InstallFiles`) / Setup Complete, and the installer copies both package groups (`Skin files`, `Fonts, language and plugin DLLs`).
