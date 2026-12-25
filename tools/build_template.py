# -*- coding: utf-8 -*-
"""Builds the MediaPortalExtension.xml for the Avalon 1.5.3.0 (MP 1.39) port."""
from __future__ import annotations

import copy
import os
import uuid
import xml.etree.ElementTree as ET
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIN = os.path.join(ROOT, "tree", "Avalon")
OTHER = os.path.join(ROOT, "tree", "_other")
ORIGINAL = os.path.join(ROOT, "_incoming", "Avalon_Skin.zip")
SECTIONS_TEMPLATE = r"C:\OpenCode\mp-tools\templates\sections.xml"
OUT = os.path.join(ROOT, "packaging", "template.xml")
NS = uuid.UUID("5d2e8f61-9b47-4c3a-a1d5-6e8f0b2c4a73")
SKIN_DEST = r"%Skin%\Avalon"
VERSION = (1, 5, 3, 5)


def relpath(path: str) -> str:
    return os.path.relpath(path, ROOT).replace(os.sep, "/")


def version(parent: ET.Element, major: int, minor: int, build: int, revision: int) -> ET.Element:
    for tag, value in (("Major", major), ("Minor", minor), ("Build", build), ("Revision", revision)):
        ET.SubElement(parent, tag).text = str(value)
    return parent


def dependency(items: ET.Element, kind: str, minimum, maximum, warn_only: bool, message: str) -> None:
    item = ET.SubElement(items, "DependencyItem")
    ET.SubElement(item, "Type").text = kind
    ET.SubElement(item, "Id")
    version(ET.SubElement(item, "MinVersion"), *minimum)
    version(ET.SubElement(item, "MaxVersion"), *maximum)
    ET.SubElement(item, "WarnOnly").text = "true" if warn_only else "false"
    ET.SubElement(item, "Message").text = message
    ET.SubElement(item, "Name").text = kind
    ET.SubElement(item, "Condition").text = "None"


def original_sections() -> ET.Element:
    # The upstream package ships a Tree View Selector section whose IncludedGroups
    # name plugin groups that do not exist in this package (the bundled plugins were
    # dropped); MpeCore's TreeViewSelector.SetValues() throws a NullReferenceException
    # on the missing groups, so the installer crashes before InstallFiles runs.
    # Use the proven Welcome / Install Section / Setup Complete template instead.
    with open(SECTIONS_TEMPLATE, encoding="utf-8-sig") as fh:
        secs = ET.fromstring(fh.read())
    for item in secs.iter("SectionItem"):
        item.set("ConditionGroup", "")
    for action in secs.iter("ActionItem"):
        if action.get("ActionType") == "InstallFiles":
            action.set("ConditionGroup", "")
    for inc in secs.iter("IncludedGroups"):
        for child in list(inc):
            inc.remove(child)
    return copy.deepcopy(secs)


def main() -> None:
    files = []
    for dirpath, _, names in os.walk(SKIN):
        for name in sorted(names):
            full = os.path.join(dirpath, name)
            files.append((relpath(full), SKIN_DEST + "\\" + os.path.relpath(full, SKIN)))
    # _other enthaelt Ordner, die schon so heissen wie die MPEI-Platzhalter
    for dirpath, _, names in os.walk(OTHER):
        for name in sorted(names):
            full = os.path.join(dirpath, name)
            rel = os.path.relpath(full, OTHER).replace(os.sep, "\\")
            files.append((relpath(full), rel))
    files.sort(key=lambda f: f[1].lower())

    root = ET.Element("PackageClass")
    ET.SubElement(root, "Version").text = "2.0"

    deps = ET.SubElement(ET.SubElement(root, "Dependencies"), "Items")
    message = ("Avalon 1.5.3.5 targets MediaPortal 1.39. Other MP1 releases are unverified; "
               "continue only if the skin engine is available.")
    dependency(deps, "MediaPortal", (1, 4, 0, 0), (1, 999, 999, 999), True, message)
    dependency(deps, "Installer", (1, 4, 0, 0), (1, 999, 999, 999), True, message)
    dependency(deps, "Skin", (1, 4, 0, 0), (1, 4, 0, 0), False, "Requires MP skin engine 1.4.0.0.")

    root.append(original_sections())

    general = ET.SubElement(root, "GeneralInfo")
    ET.SubElement(general, "Name").text = "Avalon 1.5.3.5 (MP 1.39)"
    ET.SubElement(general, "Id").text = str(NS)
    ET.SubElement(general, "Author").text = "Team Maya (joostzilla, ncoh, dlarge500); 1.39 port by gheitmann"
    ET.SubElement(general, "HomePage").text = "https://github.com/gheitmann/Avalon"
    ET.SubElement(general, "ForumPage").text = "https://forum.team-mediaportal.com/forums/avalon.553/"
    ET.SubElement(general, "UpdateUrl")
    version(ET.SubElement(general, "Version"), *VERSION)
    ET.SubElement(general, "ExtensionDescription").text = (
        "Avalon - a 1920x1080 skin with a clean, light design, fanart home layouts and "
        "optional BasicHome layouts. Unofficial MediaPortal 1.39 port (x86 and x64), "
        "original by Team Maya.")
    ET.SubElement(general, "VersionDescription").text = (
        "1.5.3.5: myextensions2.xml and myextensions2info.xml carry the invisible MPEIPlugin compatibility stub controls (10 Show Only Stable, 11 Show Only Compatible, 9 Screenshots). 1.5.3.4: myprograms.xml adapted to the 1.39 MyPrograms layout contract: the layout and views menu buttons are menubuttons (controls 2 and 5), refresh is control 4 and the window carries the invisible sort button stub (control 3). "
        "1.5.3.3: Ingested the 379 missing plugin layout/media payloads from the plugin MPEIs "
        "so the skin owns the plugin layouts (6 existing layouts adopted the plugins' invisible "
        "compatibility stub controls). Plugin packages can now drop their %Skin%\\Avalon entries. "
        "1.5.3.2: Interop.SHDocVw.dll is built as AnyCPU and WebBrowser.dll is installed to "
        "Plugins\\windows, so the bundled WebBrowser plugin loads in the MediaPortal 1.39 x64 "
        "and x86 client. "
        "1.5.3.1: ShowTimes skin fixes (hidden menu button label as current facade "
        "layout name, star rating value from #st_rating). The plugin side is "
        "ShowTimes 1.5.11. "
        "1.5.3: MediaPortal 1.39 port of Avalon 1.5.2.0 (01.01.2015). The 32 font names the "
        "skin referenced but never defined (font10, font14, TitanLight*, Segoe Light*, "
        "mediastream*, ...) are now part of fonts.xml as aliases of the Avalon font families. "
        "DefaultBasicHome/ES/Avalon.xml was re-encoded from cp1252 to UTF-8. titan.version.xml "
        "and the missing Trakt.Common skins were added so the imports resolve. About 70 missing "
        "core textures were mapped to Avalon's own artwork; Emulators2_overlay.png scaled from "
        "1928x1080 to 1920. Two dead astronomie.de image URLs in WorldWeatherAstronomy.xml "
        "removed. The bundled plugin copies for InfoService, FanartHandler, LatestMediaHandler, "
        "Moving Pictures, TVSeries, OnlineVideos and WorldWeather are no longer shipped - they "
        "would install outdated versions over a 1.39 installation. "
        "1.5.2.0: last upstream release by Team Maya.")
    ET.SubElement(general, "DevelopmentStatus").text = "Stable"
    ET.SubElement(general, "OnlineLocation")
    ET.SubElement(general, "ReleaseDate").text = "2026-12-24T00:00:00"
    ET.SubElement(general, "Tags").text = "skin,avalon,1920x1080,fanart"
    ET.SubElement(general, "Location")
    ET.SubElement(general, "PlatformCompatibility").text = "AnyCPU"

    params = ET.SubElement(ET.SubElement(general, "Params"), "Items")
    for name, value, kind in (("Icon", "", "File"),
                              ("Online Icon", "", "String"),
                              ("Configuration file", "", "Template"),
                              ("Online Screenshots", "", "String"),
                              ("Force to uninstall on update", "no", "Bool")):
        param = ET.SubElement(params, "SectionParam", Name=name)
        ET.SubElement(param, "Value").text = value
        ET.SubElement(param, "ValueType").text = kind

    items = ET.SubElement(ET.SubElement(root, "Groups"), "Items")
    for group_name, description, prefix in (
            ("Skin files", "Skin, media, logos and BasicHome layouts", SKIN_DEST),
            ("Fonts, language and plugin DLLs", "Avalon fonts, languages, AvalonConfig, editor helpers", None)):
        group = ET.SubElement(items, "GroupItem", Name=group_name)
        ET.SubElement(group, "DisplayName").text = group_name
        ET.SubElement(group, "DefaulChecked").text = "true"
        ET.SubElement(group, "Description").text = description
        file_items = ET.SubElement(ET.SubElement(group, "Files"), "Items")
        for local, destination in files:
            if prefix and not destination.startswith(prefix):
                continue
            if prefix is None and destination.startswith(SKIN_DEST):
                continue
            name = os.path.basename(local)
            item = ET.SubElement(file_items, "FileItem",
                                 InstallType="CopyFile", SystemFile="false", Modified="true")
            ET.SubElement(item, "Param1")
            ET.SubElement(item, "UpdateOption").text = (
                "NeverOverwrite" if name.lower() in ("skinsettings.xml", "avalon.settings.xml")
                else "AlwaysOverwrite")
            ET.SubElement(item, "LocalFileName").text = local
            uid = uuid.uuid5(NS, local)
            ET.SubElement(item, "ZipFileName").text = "Installer{CopyFile}\\{%s}-%s" % (uid, name)
            ET.SubElement(item, "DestinationFilename").text = destination

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    ET.ElementTree(root).write(OUT, encoding="utf-8", xml_declaration=True)
    print("%d payload entries -> %s" % (len(files), OUT))


if __name__ == "__main__":
    main()
