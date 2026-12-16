WinDurango-GUI

A lightweight Windows Qt 6 launcher for WinDurango to manage dumped game folders, copy compiled DLLs, verify EmbeddedXvd runtime files, and register packages.

Features (v2.0.0)

• Qt 6 Desktop View: Multi-column Game List table with status badges, instant search filter, toolbar shortcuts, and a live log console
• Xbox One Full-Screen Dashboard (F11 / Y): Switch between Desktop Mode and a big-screen Xbox One home dashboard with featured game cards and horizontal tiles
• XInput Controller Support (Desktop & Big Screen):
	• Desktop Mode: D-Pad / Left Stick Up & Down to select games, A to launch, Y to toggle Big Screen, Start for Settings, Back/View for Controller info
	• Big Screen Mode: D-Pad / Left Stick Left & Right to browse tiles, A to launch, X to register package, Start for Settings, B / Y to return to Desktop Mode
• Controller Connection Overlay: Detects connected XInput controllers (slots 1–4) with an Xbox 360 quadrant light ring and achievement banner
• Tabbed Settings Window: Configure default WinDurango DLL directory, auto-copy behavior, target resolution/FPS preferences, Windows Developer Mode status, and accent themes

Quick Start

1. Download WinDurangoLauncher.exe from the Releases page (or run windurango_qt.py directly with PySide6).
2. Click Add Folder and select a legally dumped game folder containing AppxManifest.xml.
3. Click Pick DLLs (or set a default path in Settings) and select your extracted WinDurango DLLs folder.
4. Click Copy DLLs to copy them into the game's Mount directory, then click Check XVD to verify xg_x.dll and xaudio2_9.dll.
5. Make sure Windows Developer Mode is enabled in Windows Settings, click Register, and press Launch.

Roadmap

• v3.0: Native C++ / Qt 6 rewrite (matching WinDurango.UI's stack) for direct native performance and smaller standalone builds.

Disclaimer

This is an independent community launcher project. No game files, firmware, or copyrighted DLLs are included—supply your own legally dumped files and official WinDurango builds.
