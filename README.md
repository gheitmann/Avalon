# Avalon for MediaPortal 1.39

## Original project

- Original repository: https://github.com/ncoH/Avalon
- Original author(s): Team Maya: joostzilla, ncoH, dlarge500
- Licence: No licence file in the repository; no licence is claimed. All rights remain with the authors.
- This repository is an unofficial MediaPortal 1.39 port maintained by the
  Mediaportal-Plugin-Team. All credit for the original work remains with its authors.

Unofficial port of the **Avalon** skin (Team Maya: joostzilla, ncoh, dlarge500)
to MediaPortal 1.39, x86 and x64. Avalon is a clean 1920x1080 skin with fanart
home layouts and optional BasicHome menus.

## Status

| Item | Value |
|---|---|
| Version | **1.5.7.1** (port of Avalon 1.5.2.0, 01.01.2015) |
| Package | `dist/Avalon-1.5.7.1-MP139.mpe1` - 2431 payload files, 164,484,345 bytes |
| Resolution | 1920x1080 (`references.xml`, skin engine 1.4.0.0) - no scaling needed |
| Verified in | MediaPortal 1.39 x64 and x86 (`Main: Skin is Avalon using theme Skin default`) |

- 1.5.3.5: MPEIPlugin compatibility stub controls added to the Extensions layouts where the skin's older layout lacked the bound control ids (myextensions2.xml 9/10/11, myextensions2settings.xml 3, myextensions2info.xml 9); P4 sweep after standalone install into both portable clients: MPEIPlugin window 801 opens on all 21 complete skins x64 and x86 with 0 missing controls, 0 skin errors.
## 1.5.3.4 — MyPrograms layout

`myprograms.xml` adapted to the 1.39 MyPrograms layout contract: View-As is a menubutton (control 2), Switch View moves to the views menubutton (control 5), Refresh becomes control 4, and the window carries the invisible sort button stub (control 3). MyPrograms no longer logs missing control ids or button type conversion errors for Avalon. P4 sweep after standalone install into both portable clients: MyPrograms window 3 opens on x64 and x86, 0 missing controls, 0 log errors, 0 skin errors.

## What the port changes

- **32 undefined font names** referenced by the skin (`font10` 160x, `TitanLight12`
  31x, `AvalonLight9` 28x, `font14` 28x, plus `font9/16/18/24/32`, `Segoe Light12/14/18/22/40`,
  `TitanLight16/20/32`, `mediastream*`, `menu`, `dingbats`, `-`) are now defined in
  `fonts.xml`, `fonts.large.xml` and `fonts.normal.xml` as aliases of the Avalon
  font families (AvalonType / AvalonType Bold / AvalonType Light, matching heights).
- `DefaultBasicHome/ES/Avalon.xml` was cp1252 encoded inside a UTF-8 declaration
  ("Películas") and is now UTF-8.
- Missing includes: `titan.version.xml` (from Titan 1.39) and the five
  `Trakt.Common.*` fallback skins (from the Trakt plugin package) were added.
- **About 70 missing core textures** were mapped to Avalon's own artwork: scroll
  arrows, DialogFile, dialog buttons, settings panel, list/checkbox textures,
  progress backgrounds, topbar buttons, `Logos\video\*` names, mouse scrollbar
  textures and the two dead astronomie.de image URLs in `WorldWeatherAstronomy.xml`.
- `Emulators2_overlay.png` scaled from 1928x1080 to 1920x1076.
- **Weather:** the header weather block and the 5-day forecast were bound to
  `#WorldWeather.*` (old World Weather plugin). The visibility conditions now also
  require `plugin.isenabled(World Weather)`, so the blocks stay hidden with
  "World Weather Lite" (which ships with 1.39 and uses different property names)
  instead of showing raw tokens.
- **AvalonConfig.dll (1.3.1.0) is not installed.** Its `Init` blocks MediaPortal
  1.39 in a registry/Documents lookup (it looks for
  `Documents\Team MediaPortal\MediaPortalDirs.xml`; 1.39 uses "Team Media Portal")
  and shows a modal message box, leaving the client stuck on the splash screen.
  Its 86 `#Avalon.*` labels were baked into the XML with the English strings from
  `Language/Avalon/en.xml`, so they no longer show raw tokens.
- **The BasicHome menu comes from `AvalonEditor.dll`** (process plugin, AnyCPU) and
  a default `%Config%\Avalon.xml` (the English DefaultBasicHome from the original
  package). Without that file BasicHome shows the raw `#topitem*` labels.
- The bundled plugin copies for InfoService, FanartHandler, LatestMediaHandler,
  Moving Pictures, TVSeries, OnlineVideos and WorldWeather are not shipped.
- **Plugin layouts owned by the skin (1.5.3.3):** 379 plugin layout/media files that
  plugin packages used to install into the Avalon folder are now shipped by the skin
  (VeraControl, MyPipes, Frustration, ClickfinderProgramGuide, MyFilms, MySports, Trakt,
  MyHexxagon, MyVideoImporter, MP-TVSeries, MovingPictures and 39 more plugins, including
  the WorldPlaces layouts). Six existing layouts (`ClickfinderProgramGuide.xml`,
  `movingpictures.xml`, `TVSeries.xml`, `mvCentral.xml`, `Trakt.RecentAdded.Episodes.xml`,
  `Trakt.RecentAdded.Movies.xml`) adopted the plugins' invisible compatibility stub
  controls; existing skin designs were kept. Five older layouts still do not define every
  control id the current plugin builds look up (`BingImage.xml`, `myextensions2.xml`,
  `MyFilms.xml`, `myprograms.xml`, `ShowTimesGUI.xml`), so those plugin packages keep
  shipping their own layouts until the Avalon layouts are updated.
- **`WebBrowser` plugin:** `WebBrowser.dll` (GUIWindow, window 16002) is installed
  to `%Plugins%\windows`; in `%Plugins%\process` MediaPortal never loaded it as a
  window plugin. `Interop.SHDocVw.dll` is built as AnyCPU so the window also works
  in the x64 client.

## Included binaries (all AnyCPU)

| File | Destination |
|---|---|
| `AvalonEditor.dll` | `%Plugins%\process` |
| `SkinTranslations.dll` | `%Plugins%\process` |
| `WebBrowser.dll` (+ `Interop.SHDocVw.dll`, `microsoft.mshtml.dll`) | `%Plugins%\windows`, `%Base%` |
| `AvalonType.ttf`, `AvalonTypeBold.ttf`, `AvalonTypeLight.ttf` | `%Fonts%` |

## Verification

| Check | Result |
|---|---|
| Static audit against 1.39 | 499 XML, 0 parse errors, 0 fonts unknown, 1.519 images, 0 images > 1920 px, 69 unresolved texture names (60 plugin windows, 9 core leftovers documented in `docs/AVALON-WORKSHEET.md`) |
| Client x64 | `Main: Skin is Avalon using theme Skin default`, Basic Home with menu, 0 `SKIN: Missing`, 0 `[Error]` |
| Client x86 | same, 0 `SKIN: Missing` |
| WebBrowser window (x64, x86) | `Window: MPWebBrowser.GUIWebBrowser init`, `Webbrowser: Open webbrowser with link: http://www.google.com`, Avalon toolbar renders and the page loads; 0 errors (x64) / baseline errors only (x86) |
| Standalone package sweep (x64, x86) | Skin package installed alone: 56/56 plugin windows open, 0 skin errors; 5 plugins log missing control ids from Avalon's own older layouts |

Credits: Avalon by Team Maya (joostzilla, ncoh, dlarge500). Port and fixes by
gheitmann. MediaPortal is a trademark of its respective owners.

## ShowTimes layout (1.5.3.6)

The skin now owns the ShowTimes layout: `tree/Avalon/ShowTimesGUI.xml` carries the per-skin layout ShowTimes 1.5.19 shipped, moved into the skin package. The older skin layout lacked the controls the plugin binds (listcontrol 50, headerLabel 51, detailsText 52, statusLabel 53, posterImage 55, fanartImage 56). ShowTimes 1.5.20 no longer ships skin files.

Package 1.5.3.6 rebuilt with the new layout (same payload file set). P4 sweep after standalone install into both portable clients: ShowTimes window 7111992 opens on x64 and x86, 0 missing controls, 0 log errors, 0 skin errors (logs/sweep-showtimes-fix-x64.log, logs/sweep-showtimes-fix-x86.log).

## MyFilms layout (1.5.3.7)

The skin carries the controls the MyFilms plugin binds (MyFilmsGUI.MyFilms [SkinControl] ids): `tree/Avalon/MyFilms.xml` now has invisible compatibility stubs for the bound ids the layout lacked (BtnGlobalUpdates 8, loadingImage 22, logos 2001, 2002, 2003, m_SearchAnimation 2080). The stubs are 1x1 at -10,-10, visible no; no design changes. MyFilms 6.1.5.1 no longer ships skin files.

Package 1.5.3.7 rebuilt with the replaced layout member(s) (tree/Avalon/MyFilms.xml); bytes otherwise identical to the previous package. P4 sweep after standalone install into both portable clients: MyFilms window 7986 opens on x64 and x86, 0 missing controls, 0 skin errors; no MyFilms layout or control type errors in MediaPortal.log (logs/sweep-myfilms-final-x64.log, logs/sweep-myfilms-final-x86.log).

## WorldPlaces layout (1.5.3.8)

WorldPlaces 2.1.22 no longer installs skin files; the skin owns its WorldPlaces layouts. `tree/Avalon/WorldPlaces.xml` now carry WorldPlaces 2.1.22 layouts from the plugin repository Skins/Avalon: status label id 8, list facade view, map image id 51 (#WorldPlaces.LocationItemMapImage), zoom button id 5 (#WorldPlaces.TranslationZoomMap), overlay #WorldPlaces.OverlayImage/#WorldPlaces.OverlayFooter.

Package 1.5.3.8 rebuilt with the replaced layout member(s); bytes otherwise identical to the previous package. P4 sweep in both portable clients: WorldPlaces window 7981 opens on all 21 selectable skins x64 and x86, 0 missing controls, 0 skin errors (logs/sweep-wp-fix-x64.log, logs/sweep-wp-fix-x86.log).

## MediaPortal 1.39 UI plugin layouts (1.5.3.9)

BingImage.xml now carries the BingImage 1.0.8 layout; they are the plugin projects' existing 1.39 per-skin layouts, the legacy layouts belonged to the discontinued upstream VolumeControl/PowerControl/ScreenControl/BingImage plugins (old window ids 7971/7983/7975/7974); the 1.39 plugin projects generated per-skin layouts for all maintained skins, the same layouts the other skins already carry. 

Package 1.5.3.9 rebuilt with the replaced layout member(s); bytes otherwise identical to the previous package. P4 sweep after standalone install in both portable clients: VolumeControl (3362), PowerControl (3361), ScreenControl (3359), BingImage (3356) and MailTip (7970) windows open on the 8 rebuilt skins x64 and x86, 0 missing controls, 0 log errors, 0 skin errors (logs/sweep-ui133-x64.log, logs/sweep-ui133-x86.log, logs/sweep-ui133-amped-mailtip-x64.log).

## MyFilms detail layout compatibility (1.5.4.0)

MyFilms 6.1.5.1 no longer installs skin files; the skin owns its MyFilms layouts. `MyFilmsDetail.xml`, `MyFilmsDialogRating.xml` now carry the invisible MyFilms compatibility stubs the plugin binds ([SkinControl] fields of MyFilmsDetail / MyFilmsDialogSetRating: facadePersons 50, facadeMovieThumbs 51, ImgMovieThumbsDir 1002, dummyFacadeMovieThumbsAvailable 45, BtnMaj/BtnFirst/BtnLast 107/106/105, BtnTraktMenu 110, ImgDetFilm/ImgDetFilm2 2024/2023, ImgID2001/2002/2003/2012, ImgDD 2072, m_SearchAnimation 2080, ImgFanart/ImgFanartDir 1000/1001; rating dialog LblRating 5) and the rating heading (id 2) is a fadelabel like the plugin's own layout. Stubs are 1x1 at -10,-10 with `visible no`; no design changes. 

Package 1.5.4.0 rebuilt with the replaced layout member(s); bytes otherwise identical to the previous package. P4 sweep in both portable clients: MyFilmsDetail window 7987 and MyFilmsDialogRating window 7988 open on all 21 selectable skins x64 and x86, 0 missing controls, 0 type errors, 0 skin errors (logs/sweep-myfilms-detail-x64.log, logs/sweep-myfilms-detail-x86.log).

## MediaPortal 1.39 plugin layout fixes (1.5.5.0)

Round-2 plugin layout fixes for MediaPortal 1.39: `HTPCInfoSummary.xml`, `SleepControl.xml`, `mvCentral.xml`. Control types in the plugin-owned [SkinControl] layouts match the classes the plugins cast to, missing textures are shipped by the skin, SleepControl (window 3360) and HTPCInfoSummary carry the controls the plugins bind.

Package 1.5.5.0 rebuilt with the replaced/added payload members; bytes otherwise identical to the previous package. Retested in both portable clients after the round-2 fixes; see mp-tools/final-verification for the per-case evidence.

## DialogText layout (1.5.6.0)

`DialogText.xml` now carries the controls the MediaPortal built-in GUIDialogText binds (id 2 close button, id 3 textbox, id 4 heading label). The skin had a heading label with id 1 and no close button, so GUIDialogText.SetHeading failed with a NullReferenceException and VeraControl's connection error dialog could not be shown.

Package 1.5.6.0 rebuilt with the replaced layout member; bytes otherwise identical to the previous package.

<!-- final-verification-screenshots -->
## Screenshots

Curated fullscreen screenshots from the MediaPortal 1.39 end-to-end verification (Avalon, x64, 1920x1080):

| Skin | View | Screenshot |
| --- | --- | --- |
| Avalon | WorldWeather main window | ![Avalon - Avalon - WorldWeather main window](docs/screenshots/x64-Avalon-main-01.png) |
| Avalon | WorldWeather interaction state | ![Avalon - Avalon - WorldWeather interaction state](docs/screenshots/x64-Avalon-interact-02.png) |

## MailTip footer buttons (1.5.7.0)

`MailTip.xml`: the five footer buttons (control ids 2, 3, 4, 5, 9) are wider so "Loeschen/Papierkorb", "Alle loeschen", "Anhaenge speichern" and "Synchronisieren" are no longer clipped.

Package 1.5.7.0 rebuilt with the replaced layout member; bytes otherwise identical to the previous package.

## MediaPortal 1.39 REVIEW baseline fixes (1.5.7.1)

MediaPortal 1.39 skin layout fix.

* Add `SkinInfo.xml` (window 7982, MediaPortal.Plugins.mySkinInfo.GUISkinInfo) with the contract controls 0, 1, 2 and 3 (skin info page with Back control). The skin previously had no layout for window 7982, so the plugin window fell back to the missing-skin-file screen.
* Package 1.5.7.1 rebuilt with the added payload member; all other bytes unchanged.
* Retested in both portable MediaPortal 1.39 clients (x64/x86); the SkinInfo window opens with the skin info page and Escape returns to Basic Home.
