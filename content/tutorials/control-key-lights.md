---
title: Control Elgato Key Lights
description: Brightness and colour on knobs, on and off on buttons.
need: a Key Light, Key Light Air, Key Light Mini or Light Strip that is already on your network.
shot: plugin-keylights
---
## 1. Install the plugin

Open **Store › Plugins**, find **Key Lights** and press **Install**, then **Open**.

![The plugin store](shot:store-plugins)

## 2. Find your lights

Press **Activate**. Lights on the same network are found by themselves and appear on the **Lights** tab.

If Windows asks whether to let Node.js use your network, allow it on private networks. Node.js is what runs the plugin.

![The Lights tab with a strip for each light](shot:plugin-keylights)

Each light has a strip with its brightness, its colour knobs and a bulb to switch it.

If a light is missing, type its IP address into **Add a light by address**. Elgato's own app shows the address in the light's settings.

## 3. Put brightness on a knob

On the **Mixer** page, open a channel's list, choose **Key Lights**, then the light or **All lights**, then **Brightness**. The channel's mute button turns the light off and on.

**Temperature** works the same way: up is cooler, down is warmer. Light Strips also have **Hue** and **Saturation**.

## 4. Put on and off on a button

On the **Buttons** page, press **Edit** beside a button, then **+ Add step**. Pick **Key Lights** and choose the action that toggles the light or all lights. For the up and down actions, type how far to go in **Change by**.

## An idea: one button to go live

Add one step to turn the lights on, one to start your streaming program and a **Mute** step set to **Unmute** for your microphone. One press does all three.
