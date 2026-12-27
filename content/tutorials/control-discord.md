---
title: Control Discord from your desk
description: Mute, deafen, and a fader for each person in your voice channel.
need: Discord on the same PC. Setting it up takes about two minutes, once.
shot: plugin-discord-screen
---
First install the plugin: open **Store › Plugins** and press **Install** beside **Discord**.

Discord only lets an application that you own control your Discord, so you first make a small one of your own.

## 1. Make a Discord application

1. Open the [Discord Developer Portal](https://discord.com/developers/applications) and sign in with the account you use every day.
2. Press **New Application**, name it *MixerCraft* and press **Create**.
3. Open **OAuth2** in the menu on the left.
4. Under **Redirects**, press **Add Redirect**, type `http://localhost/` and press **Save Changes**.

Keep the page open for the next step.

## 2. Copy the two codes

In MixerCraft, open **Plugins › Discord › Settings**.

1. Copy the **Client ID** from the web page into **Client ID**.
2. On the web page press **Reset Secret**, confirm, and paste the new secret into **Client Secret** straight away. Discord shows it only once.

!!! warning "Keep the secret to yourself"
    Treat it like a password. It stays in your `Settings` folder, so do not share that folder or show the page on a stream.

## 3. Connect

With Discord running, press **Turn on**. Discord asks for permission: press **Authorize**. You only do this once.

The **Discord** tab says **Connected**, and its switches and strips are live.

![The Discord plugin's own page](shot:plugin-discord-screen)

## 4. Put it on the controller

On the **Mixer** page, open a channel's list and choose **Discord**:

* **Input device** is your microphone level. Its mute button mutes you.
* **Output device** is how loud you hear everyone. Its mute button deafens you.
* **People in voice** holds a fader for each person, listed while you are in a voice channel with them.

On the **Buttons** page, the **Discord** kind of step has mute, deafen, push-to-talk and more. Each button is lit while its setting is on.

## If it does not connect

* The Developer Portal and the Discord app must use the same account.
* The redirect must be exactly `http://localhost/`, with the last slash.
* Read the **Status** line on the **Settings** tab, then press **Reconnect**.

The [plugin's page](/plugins/discord/) lists every control.
