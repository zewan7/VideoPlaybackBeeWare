# Palm Video (掌上视频)

A modern, lightweight Android video application built entirely in Python using the [BeeWare](https://beeware.org/) (Toga) framework. 

## Features
- **HTML5 Video Playback**: Seamlessly loads and plays network video streams.
- **Save to Gallery**: Native Android integration to download videos directly to the system's `Movies` directory and auto-scan them into the Photo Gallery.
- **Immersive UI**: Full-screen playback with custom modern UI styling and no default action bars.
- **100% Python**: Core application logic and native bridge interactions written in Python.

## Prerequisites
- Python 3.8+
- [Briefcase](https://briefcase.readthedocs.io/en/latest/) (BeeWare packaging tool)
- Android SDK & Java JDK (automatically managed by Briefcase)

## Running Locally

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/PalmVideo.git
   cd PalmVideo
   ```

2. Install dependencies:
   ```bash
   pip install briefcase
   ```

3. Build and Run on Android:
   ```bash
   # Create the Android project
   briefcase create android

   # Build the APK
   briefcase build android

   # Run on an attached device or emulator
   briefcase run android
   ```

## Creating a Release APK
To generate a standalone APK for sharing:
```bash
briefcase build android --release
```
*(Note: A fully signed release requires configuring your Android Keystore).*

## Project Structure
- `src/palm_video/app.py`: Main application logic, UI layout, and Android native bindings.
- `pyproject.toml`: App configuration, permissions, and dependencies.
- `src/palm_video/resources/`: App icons and static assets.

## License
MIT License
