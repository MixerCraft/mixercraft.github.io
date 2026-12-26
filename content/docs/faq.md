---
title: Questions
description: Short answers to common questions.
---
## Is it free?

Yes. MixerCraft is open source under the [MIT licence](/licence/), for personal and commercial use. If you like it, you can [donate on Ko-fi]({{kofi}}).

## Does it work on Mac or Linux?

No. It controls volumes through Windows' own audio system. It needs 64-bit Windows 10 (version 2004 or later) or Windows 11.

## Will my controller work?

If Windows sees it as a MIDI device, yes. {{controllers}} controllers have a [ready-made profile](/controllers/), and you can [teach MixerCraft](/tutorials/teach-a-controller/) any other.

## Can I use it without a controller?

MixerCraft is made for a controller, but the mixer and plugins also work on screen with a mouse. On the warning at the top of the **Mixer** page, press **Use without MIDI**.

Without a controller some things are limited. You cannot record, or use press gestures such as hold and double press, and there are no button lights, motor faders or on-screen volume bar. **Test** on the **Buttons** page still does most actions.

## Can I use it at the same time as MIDI Mixer?

Not with the same controller. Windows lets only one program use a controller at a time. Close one before you open the other.

## Do my MIDI Mixer profiles and plugins work?

Yes, with a few exceptions. See [MIDI Mixer compatibility](/docs/compatibility/).

## Can one fader control two apps?

Yes. Tick both in the [channel's list](/docs/mixer/#several-things-on-one-fader).

## Can a fader go above 100 %?

No. Windows app volumes stop at 100 %. A single sound on the [soundboard](/docs/soundboard/) can be made louder.

## Can it save the last minute of sound?

No. [Recording](/docs/recording/) starts when you press the button.

## Why does Windows warn me about it?

The program is not code-signed, so Windows does not know who made it. You can read the [source code]({{app}}), [check your download](/docs/install/#check-the-download), or [build it yourself](/docs/build-from-source/).

## How do I ask for a feature?

Suggest it on our [Discord]({{discord}}), or [open an issue on GitHub]({{app}}/issues).

## Where can I get help?

Join our [Discord]({{discord}}) to ask questions and share your setup.

## Can a fader change my monitor's brightness?

Yes, if your monitor supports DDC/CI, which most desktop monitors do. Choose it under **Monitor brightness** on the **Mixer** page. Laptop screens are not listed. See [Monitor brightness](/docs/mixer/#monitor-brightness).
