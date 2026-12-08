# iPhone Duo Style Taskbar Status Icon

A Windhawk mod for Windows 11 that combines Wi-Fi, battery, and volume indicators into one iPhone Duo-inspired circular status icon.

![Taskbar icon](docs/taskbar-icon.png)

## Features

- A 220-degree battery progress arc with a volume fallback for systems without a battery.
- Wi-Fi signal, Ethernet, and offline states in the center of the icon.
- Four volume levels, with hollow rings while muted.
- Semantic charging, low-battery, battery-saver, and offline colors, plus a monochrome mode.
- Localized status tooltips.
- Native Quick Settings click behavior, hover behavior, and mouse-wheel volume control.
- Hovering requests a fresh status read and plays a short one-shot animation.
- Optional smooth animations, with adjustable duration and instant-update mode.
- Manual icon size from 16 to 48 pixels, plus ring thickness and track opacity controls.

## Requirements

- Windows 11
- [Windhawk](https://windhawk.net/)

## Install

1. Open Windhawk.
2. Choose **Create New Mod**.
3. Paste the contents of [`mods/taskbar-iphone-duo-status.wh.cpp`](mods/taskbar-iphone-duo-status.wh.cpp).
4. Compile and enable the mod.

The source follows Windhawk's single-file mod format and is ready for submission to the official [windhawk-mods](https://github.com/ramensoftware/windhawk-mods) collection.

## License

MIT
