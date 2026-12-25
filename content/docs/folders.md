---
title: Folders and backup
description: Where MixerCraft keeps everything, and how to move or back it up.
---
MixerCraft is portable: everything is in folders beside the program.

| Folder | Contents |
|---|---|
| `Settings` | Your settings, what channels and buttons do, and plugin data |
| `Profiles` | Controller profiles |
| `Plugins` | Installed plugins |
| `Themes` | Themes you have made |
| `Sounds` | Soundboard files. Recordings are in `Sounds\Recordings` |
| `Logs` | Log files |
| `Defaults` | The profiles and plugins that come with MixerCraft. Each is copied into your folders once |
| `Node` | Node.js, which runs plugins |

**Settings › General › Folders** has a button to open each one.

## Back up

Quit MixerCraft and copy the whole folder. For the smallest useful backup, copy `Settings`, `Profiles`, `Plugins`, `Themes` and `Sounds`.

!!! note "Keep it private"
    `Settings` holds what you typed into plugins, such as a Discord Client Secret. Do not share that folder.

## Move to another PC

Copy the folder across and run it. Choose devices again where a channel or button uses one, because Windows gives each PC's devices different names. Sound files kept outside the MixerCraft folder need copying too.

## Another place

* If the program's folder cannot be written to, MixerCraft uses `%LOCALAPPDATA%\MixerCraft`.
* Set the `MIXERCRAFT_HOME` environment variable to a folder to keep everything there. This also lets you run several separate copies.
