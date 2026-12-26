---
title: Control OBS Studio from your desk
description: Scenes, recording and streaming on buttons, and your OBS audio on faders.
need: OBS Studio 28 or newer. Nothing has to be added inside OBS.
shot: plugin-obs
---
## 1. Switch on the server in OBS

1. In OBS, open **Tools**, then **WebSocket Server Settings**.
2. Tick **Enable WebSocket server**.
3. Press **Show Connect Info** and keep the password to hand.

## 2. Install the plugin

Open **Store › Plugins**, find **OBS Studio** and press **Install**, then **Open**.

On the **Settings** tab, type the password into **WebSocket password**, then press **Activate**.

Leave **Address** and **Port** blank when OBS runs on the same PC. For OBS on another PC, type that PC's address and let OBS through its firewall.

## 3. Put your audio on faders

On the **Mixer** page, open a channel's list, choose **OBS Studio** and pick a source. The fader follows the same curve as the one in OBS, the meter shows the level and the channel's mute button mutes it in OBS.

The **Controls** tab has the same sources as strips, with switches for the stream and recording.

![The OBS Studio plugin's Controls page](shot:plugin-obs)

## 4. Put scenes on buttons

On the **Buttons** page, press **Edit** beside a button, then **+ Add step**. Pick **OBS Studio** and choose a scene. Do the same for each button. The button for the live scene is lit.

**Streaming**, **Recording**, **Replay buffer**, **Show or hide source** and **Filters** have their own headings in the same list.

![The OBS Studio menus on a button](shot:plugin-menu)

## If it does not connect

* The server must be ticked in OBS, and OBS must be open.
* Copy the password again from **Show Connect Info**.
* Read the **Status** line on the **Settings** tab, then press **Connect again**.

The [plugin's page](/plugins/obs-studio/) lists what it can do.
