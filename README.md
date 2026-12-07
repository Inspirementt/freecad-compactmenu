# Compact Menu for FreeCAD

A small GUI extension that adds a toolbar button using FreeCAD's application icon. Clicking it opens a popup containing the current top-level FreeCAD menus. The original menu actions are reused, rather than reimplemented.

On startup, the extension hides the traditional menu bar and replaces it with a button located to the left of the workbench dropdown.

## Install

Install through FreeCAD's Addon Manager.

Alternatively, clone this repository into
your FreeCAD Mod directory.

## Notes

- The toolbar is created automatically at startup.
- The traditional menu bar is hidden, not deleted.
- The popup is rebuilt each time it opens so it can reflect menus added by
  the active workbench.
- The toolbar is inserted to the left of the workbench dropdown.
- The toolbar is deliberately non-movable and non-floatable.

## Uninstall / recovery

Close FreeCAD and remove the `CompactMenu` folder from the `Mod` directory.
If the menu bar is hidden and you need to restore it before uninstalling,
use the "Show traditional menu bar" entry in the popup.
