---
title: Install MixerCraft
short: Install
description: Unzip it, run it, and you are done. There is no installer.
---
## What you need

* 64-bit Windows 10 (version 2004 or later) or Windows 11
* A MIDI controller connected by USB, or any device that Windows lists as a MIDI input

## Install

1. [Download the zip file](/download/).
2. Right-click it and choose **Extract All**. Pick a folder you can write to, such as Documents. Do not run MixerCraft from inside the zip.
3. Open the **MixerCraft** folder and run **MixerCraft.exe**.

If Windows shows **Windows protected your PC**, choose **More info**, then **Run anyway**. The program is not code-signed, so Windows asks the first time.

### Check the download

Each release has a `SHA256SUMS.txt` file on its [release page]({{app}}/releases). To compare it with your download, run this in PowerShell:

```powershell
Get-FileHash .\{{zipname}}
```

The long number should be the same as the one in the file.

## Where things are kept

Everything stays in the MixerCraft folder: settings, profiles, plugins, sounds and logs. You can move the folder, copy it to another PC or keep it on a USB stick. See [Folders and backup](/docs/folders/).

If the folder cannot be written to (inside Program Files, for example), MixerCraft keeps its files in `%LOCALAPPDATA%\MixerCraft` instead.

## Start with Windows

In **Settings › General › Window and tray**, switch on **Start MixerCraft when Windows starts**. Add **Start minimised** to have it wait in the tray or on the taskbar.

## Remove it

Switch off **Start MixerCraft when Windows starts** if it is on, quit MixerCraft, then delete its folder.
