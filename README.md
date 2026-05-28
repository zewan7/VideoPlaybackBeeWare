# Palm Video (掌上视频)

[English](#english) | [中文](#中文)

---

<h2 id="中文">🇨🇳 中文说明</h2>

一款现代、轻量级的安卓视频播放应用，完全使用 Python 和 [BeeWare](https://beeware.org/) (Toga) 框架开发。

### ✨ 核心功能
- **HTML5 视频播放**：内嵌原生 WebView 组件，无缝加载和播放网络视频流。
- **保存到相册**：调用 Android 原生 `DownloadManager` API，一键将视频下载到系统 `Movies` 目录，并自动同步至相册图库。
- **沉浸式 UI**：移除了默认的系统标题栏（ActionBar），实现全屏沉浸式的视频播放体验，搭配现代化的 UI 设计。
- **100% Python 编写**：无论是核心业务逻辑，还是与 Android 底层接口的交互（如动态权限申请），均由 Python 实现。

### 🛠️ 环境依赖
- Python 3.8+
- [Briefcase](https://briefcase.readthedocs.io/en/latest/) (BeeWare 官方打包工具)
- Android SDK & Java JDK (由 Briefcase 自动管理)

### 🚀 本地运行指南

1. 克隆项目到本地：
   ```bash
   git clone https://github.com/zewan7/VideoPlaybackBeeWare.git
   cd VideoPlaybackBeeWare
   ```

2. 安装 Briefcase 依赖：
   ```bash
   pip install briefcase
   ```

3. 在安卓设备上编译并运行：
   ```bash
   # 初始化安卓工程
   briefcase create android

   # 编译 APK 包
   briefcase build android

   # 运行在已连接的手机或模拟器上
   briefcase run android
   ```

### 📦 打包与分发
如果你想生成一个独立的 APK 安装包发给朋友测试：
```bash
briefcase build android
```
Debug 版本的安装包生成路径位于：`build/palm_video/android/gradle/app/build/outputs/apk/debug/app-debug.apk`

*(注意：若要发布到应用商店，请配置你的 Android Keystore 并执行 release 打包)*

### 📁 项目结构
- `src/palm_video/app.py`: 应用的主逻辑、界面布局以及与 Android 原生接口的交互代码。
- `pyproject.toml`: 项目的配置文件，包含权限声明（网络、存储等）、应用名称和依赖项。
- `src/palm_video/resources/`: 存放应用的高清图标及其他静态资源。

### 📄 开源协议
MIT License

---

<h2 id="english">🇬🇧 English Description</h2>

A modern, lightweight Android video application built entirely in Python using the [BeeWare](https://beeware.org/) (Toga) framework. 

### ✨ Features
- **HTML5 Video Playback**: Seamlessly loads and plays network video streams.
- **Save to Gallery**: Native Android integration to download videos directly to the system's `Movies` directory and auto-scan them into the Photo Gallery.
- **Immersive UI**: Full-screen playback with custom modern UI styling and no default action bars.
- **100% Python**: Core application logic and native bridge interactions written in Python.

### 🛠️ Prerequisites
- Python 3.8+
- [Briefcase](https://briefcase.readthedocs.io/en/latest/) (BeeWare packaging tool)
- Android SDK & Java JDK (automatically managed by Briefcase)

### 🚀 Running Locally

1. Clone the repository:
   ```bash
   git clone https://github.com/zewan7/VideoPlaybackBeeWare.git
   cd VideoPlaybackBeeWare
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

### 📦 Creating a Release APK
To generate a standalone APK for sharing:
```bash
briefcase build android
```
*(Note: A fully signed release requires configuring your Android Keystore).*

### 📁 Project Structure
- `src/palm_video/app.py`: Main application logic, UI layout, and Android native bindings.
- `pyproject.toml`: App configuration, permissions, and dependencies.
- `src/palm_video/resources/`: App icons and static assets.

### 📄 License
MIT License
