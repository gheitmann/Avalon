# NOTICE

Avalon for MediaPortal 1.39 is an unofficial community port.

## Original project

- Name: Avalon (MediaPortal 1 skin)
- Version used as the base: 1.5.2.0 (01.01.2015), repository package `Avalon_Skin.zip`
- Authors: Team Maya - joostzilla, ncoh, dlarge500
- Homepage: https://github.com/ncoH/Avalon (last push 06.02.2014)
- Forum: https://forum.team-mediaportal.com/forums/avalon.553/
- Licence: the repository package ships no licence file. No licence is claimed;
  all rights in the design, artwork and XML remain with Team Maya. This repository
  carries only the changes needed for MediaPortal 1.39 and the packaging metadata.

## Changes made for this port

1. Undefined font names added to `fonts.xml`, `fonts.large.xml`, `fonts.normal.xml`
   as aliases of the Avalon font families.
2. `DefaultBasicHome/ES/Avalon.xml` re-encoded from cp1252 to UTF-8.
3. `titan.version.xml` and `Trakt.Common.{Episodes,Movies,People,Shows,Users}.xml`
   added from the 1.39 Titan / Trakt skins so the imports resolve.
4. Missing core textures mapped to Avalon's own artwork; `Emulators2_overlay.png`
   scaled 1928x1080 -> 1920x1076; dead URLs in `WorldWeatherAstronomy.xml` removed.
5. Weather visibility bound to `plugin.isenabled(World Weather)`.
6. 86 `#Avalon.*` labels replaced with the English strings from
   `Language/Avalon/en.xml` (the setting plugin cannot run, see README).
7. `AvalonConfig.dll` 1.3.1.0 is not redistributed in the package (kept in
   `tree/_disabled` for reference); the bundled plugin copies for InfoService,
   FanartHandler, LatestMediaHandler, Moving Pictures, TVSeries, OnlineVideos and
   WorldWeather are not shipped.
8. Packaging metadata for MediaPortal 1.39 (extension id, English description,
   sections).

## Third-party rights

- MediaPortal is a trademark of its respective owners. This port is not affiliated
  with or endorsed by the MediaPortal team.
- The plugin windows in the skin belong to their respective plugin authors.
