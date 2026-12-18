# Avalon 1.5.2.0 — Port-Worksheet (MediaPortal 1.39)

1.5.3.1: ShowTimes skin files updated (hidden menu button label, rating value
label); plugin side is ShowTimes 1.5.11.

Stand: Intake, Audit und erste Reparaturen erledigt. Noch kein Paket, kein Client-Test.

## Quelle

| | |
|---|---|
| Paket | `Avalon_Skin.zip` (MPE1, 202 MB, 4099 Manifest-Einträge, 4088 Dateien entpackt) |
| Name / Version | „MediaPortal" / **1.5.2.0**, Release 01.01.2015 |
| Autoren | Team Maya (joostzilla, ncoh, dlarge500) |
| Homepage | https://github.com/ncoH/Avalon (letzter Push 06.02.2014) |
| Forum | https://forum.team-mediaportal.com/forums/avalon.553/ |
| Zielstruktur | `%Skin%\Avalon` (4059), `%Language%\Avalon` (13), `%Plugins%\process` (6), `%Base%\Interop.SHDocVw.dll` + `microsoft.mshtml.dll` (2+2) |
| Auflösung | references.xml **1920×1080**, Version 1.4.0.0 (kein Skalieren) |
| Entpackt nach | `C:\OpenCode\Avalon\tree\Avalon` + `_other\{%Base%,%Fonts%,%Plugins%,%Language%}` |

Mitgelieferte Binaries (alle **AnyCPU**):

| Datei | Größe | Ziel |
|---|---|---|
| `AvalonConfig.dll` | 89.600 B | `%Plugins%\Windows` |
| `AvalonEditor.dll` | 77.824 B | `%Plugins%\process` |
| `SkinTranslations.dll` | 12.800 B | `%Plugins%\process` |
| `WebBrowser.dll` | 23.040 B | `%Plugins%\process` |
| `Interop.SHDocVw.dll`, `microsoft.mshtml.dll` | – | `%Base%` |

Schriften: `AvalonType.ttf`, `AvalonTypeBold.ttf`, `AvalonTypeLight.ttf` (in `_other\%Fonts%`).

## Audit (1.39, `audit_skin.py`)

| Messung | vorher | jetzt |
|---|---|---|
| XML-Dateien | 493 | 499 |
| Bilder | 1.519 | 1.519 |
| Bilder > 1920 px | 1 (`Media\Emulators2_overlay.png` 1928×1080) | 0 (auf 1920×1076 skaliert) |
| Parse-Fehler | 1 (`DefaultBasicHome\ES\Avalon.xml`, cp1252 in utf-8-deklarierter Datei) | **0** |
| unbekannte Fontnamen | 32 | **0** |
| fehlende Includes | 7 (`titan.version.xml`, 5× `Trakt.Common.*` , `common.fanart.MvCentral.xml`) | 1 (`common.fanart.MvCentral.xml`, mvCentral-Plugin) |
| unaufgelöste Texturen | 139 | 140 (140 = 80 Kern-nah + 60 Plugin-nah) |
| Fenster-IDs | 757 | 758 |

## Erledigte Reparaturen

1. **Fonts** (`mp-tools\avalon_fonts.py`): 32 fehlende Namen als Aliase in `fonts.xml`, `fonts.large.xml`, `fonts.normal.xml` ergänzt — auf die Avalon-Familien verteilt (AvalonType / AvalonType Bold / AvalonType Light mit passender Höhe):
   `font9, font10, font101, font10bold, font12bold, font14, font16, font18, font24, font32, 10, menu, -, dingbats, AvalonLight1, AvalonLight9, AvalonLightB12, Segoe Light12/14/18/22/40, TitanLight12/16/20/32, mediastream10/11c/11tc/12tcb/16/16tcb`
   (häufigste: `font10` 160×, `TitanLight12` 31×, `AvalonLight9` 28×, `font14` 28×)
2. **Encoding**: `DefaultBasicHome\ES\Avalon.xml` von cp1252 auf UTF-8 umgeschrieben (Tag „Películas").
3. **Includes**: `titan.version.xml` aus Titan 1.39 kopiert; `Trakt.Common.{Episodes,Movies,People,Shows,Users}.xml` aus den Trakt-Titan-Fallback-Skins (unser Trakt-6.0.7.999-Repo) nach Avalon kopiert.
4. **Bildgröße**: `Media\Emulators2_overlay.png` 1928×1080 → 1920×1076.

## Offen — Texturen (140 Namen)

**Kern-nah (ca. 80)** — müssen auf Avalon-eigene Grafiken umgebogen werden (Vorschläge aus `mp-tools\avalon_suggest.py` liegen vor):

- Dialoge: `dialogue_shutdown_focus/nofocus`, `dialogue_ok_focus/nofocus`, `small_button_focus/nofocus`, `osd_progress_background.png`, `dialog_schedule_rec.png`, `black.bmp`, `lock.png`, `dialogtop/middle/bottom.png` (File Explorer_dialog)
- Settings: `settings_main_panel.png`, `page_up/down_settings_focus/nofocus`, `recording_background_focus/nofocus`, `settings_logo.png`, `settings_button_checkmark_focus.png`, `BluRay_regions.png`, `backslide2.png`, `icon_settings.png`
- Fenster-Hintergründe: `background_thumbs.png`, `background_filmstrip.png`, `basichome_fanart_overlay.png`, `tvhome_bg.png`, `programs_bg.png`, `streamed_overlay.png`, `playback_background.png`, `context_background_cropsettings.png`
- OSD/TV: `video±2x..32x.png` (10), `video-pause.png`, `button_green_focus_165x32.png` (+nofocus), `osd_settings_bookmark_focus/nofocus`, `osd_progress_back.png`, `osd_progress_background_tvhome.png`, `television_logo.png`, `listcontrol_recordings_item(.selected).png`, `album_background_focus/nofocus`
- Grundgerüst: `menu_list_focus.png`, `list_sub_nofocus.png`, `mouse_left/right_horizontal/vertical.png`, `now_playing_menuitem(.selected).png`, `panel_thumbs.png`, `list_picture_shadow` → `list_poster_shadow.png`, `missing_coverart.png`, `VisualizationTrackInfo.png`, `logo_crossfade.png`, `music_thumb_big_overlay_reflect.png`
- Filme/Logos: `movingpictures.importer` (3), `Logos\video\*.png` (7 — Palette 43/45/178 statt 133/235), `movingpictures.Info`
- Topbar: `button_shutdown_focus/nofocus`, `button_tvdesktop_focus/nofocus`, `Basic_focus/nofocus`
- WorldWeatherAstronomy.xml: 2 tote URLs (`http://www.astronomie.de/...gif`) → `<imagepath>` leeren

**Plugin-nah (ca. 60)** — nur dokumentieren (Plugin-Fenster): Trakt (Titan-Skin-Dateien in Avalon: `fanart_overlay.png`, `icon_plugin.png`, `panel_list.png`, `list_lines.png`, `filmstrip_overlay.png`, `BasicHomeSubBG.png`, `scrollbar_bg_hor.png`, `panel_trakt_profile.png`, `listcontrol_item_selected_trakt.png`, `panel_tvseries_widebanner.6x2.png`, `traktVIP.png`, `Action_nofocus.png`), Clickfinder, Argus, MyFilms, mvCentral, TVSeries, TvWishList, OnlineVideos, MyMusicCoverArtGrabber, FritzManager, LogoManager, rockstar, ShoutcastDirectory, VideoSearch, myprograms, LastFM.

## Nächste Schritte

1. Kern-nahe Texturen umbiegen (Map-Tabelle wie bei StreamedMP `streamed_fix.py`; Ziel: 0 unaufgelöste Namen in Kernfenstern)
2. Plugin-nahe Texturnamen in der README dokumentieren
3. MPEI bauen: Template aus Original-xmp2 (`convert_xmp2.py`) mit den vier AnyCPU-DLLs + Fonts; Version 1.5.3.0 (MP 1.39)
4. x64/x86-Client-Test (Skin laden, BasicHome + Settings + OSD-Screenshot, Log)
5. README/NOTICE (englisch), Repo `gheitmann/Avalon`, Release, Liste/Wiki nachziehen
