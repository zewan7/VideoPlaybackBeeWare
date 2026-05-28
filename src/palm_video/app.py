import toga
from toga.style import Pack
from toga.style.pack import COLUMN, ROW
import httpx
import asyncio
import os

class DeviceInfoApp(toga.App):
    VIDEO_API = "https://tucdn.wpon.cn/api-girl/index.php?wpon=json"

    def startup(self):
        # ✅ 使用简单的 COLUMN 布局
        main_box = toga.Box(style=Pack(direction=COLUMN, margin=5))

        self.status_label = toga.Label(
            "点击下方按钮播放视频",
            style=Pack(text_align="center", margin_bottom=5)
        )

        # ✅ 创建 WebView 并设置初始内容
        self.video_player = toga.WebView(
            style=Pack(flex=1, background_color="black")
        )
        # 设置初始空白内容
        self.video_player.set_content("about:blank", "<html><body style='background:#000;'></body></html>")

        # 记录当前播放的视频 URL
        self.current_video_url = None

        # ✅ 底部按钮组
        button_box = toga.Box(style=Pack(direction=ROW, margin_top=5))
        
        btn_play = toga.Button(
            "播放新视频",
            on_press=self.fetch_and_play_video,
            style=Pack(flex=1, padding_right=5)
        )
        
        btn_save = toga.Button(
            "保存到相册",
            on_press=self.save_video,
            style=Pack(flex=1, padding_left=5)
        )
        
        button_box.add(btn_play)
        button_box.add(btn_save)

        main_box.add(self.status_label)
        main_box.add(self.video_player)
        main_box.add(button_box)

        self.main_window = toga.MainWindow(title=self.formal_name)
        self.main_window.content = main_box
        self.main_window.show()

    async def fetch_and_play_video(self, widget):
        try:
            self.status_label.text = "⏳ 正在获取视频地址..."
            widget.enabled = False

            # 1. 获取视频 URL
            async with httpx.AsyncClient(timeout=10.0) as client:
                response = await client.get(self.VIDEO_API)
                data = response.json()

            if data.get("error") != 0 or data.get("result") != 200:
                raise ValueError(f"API返回错误: {data}")

            video_url = data.get("mp4", "")
            if not video_url:
                raise ValueError("API未返回视频地址")

            if video_url.startswith("//"):
                video_url = f"https:{video_url}"

            # 缩短显示文本，避免 Label 溢出
            self.status_label.text = "▶️ 正在播放"
            
            self.current_video_url = video_url

            # 2. 创建 HTML 页面
            html_content = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1">
    <style>
        body, html {{ margin: 0; padding: 0; width: 100%; height: 100%; background: #000; display: flex; justify-content: center; align-items: center; }}
        video {{ width: 100%; max-height: 100%; object-fit: contain; outline: none; }}
    </style>
</head>
<body>
    <video id="myVideo" src="{video_url}" controls autoplay muted playsinline></video>
    <script>
        // 尝试通过 JS 强制播放
        var v = document.getElementById('myVideo');
        v.play().catch(function(e) {{
            console.log("Autoplay prevented: ", e);
        }});
    </script>
</body>
</html>"""

            # 3. 加载 HTML 播放器
            print(f"Loading video HTML for: {video_url}")
            # --- 安卓 WebView 原生播放支持补丁 ---
            try:
                from android.webkit import WebChromeClient
                native_webview = self.video_player._impl.native
                native_webview.setWebChromeClient(WebChromeClient())
                native_webview.getSettings().setMediaPlaybackRequiresUserGesture(False)
                
                # 极其关键：绕过 Toga 原生 set_content 的 bug
                native_webview.loadDataWithBaseURL("https://tucdn.wpon.cn", html_content, "text/html", "utf-8", None)
                print("Android native WebView loadDataWithBaseURL executed.")
            except Exception as e:
                import traceback
                print("Failed to configure Android WebView natively:")
                traceback.print_exc()
                # 兜底
                self.video_player.set_content("https://tucdn.wpon.cn", html_content)
            # -------------------------------------

        except Exception as e:
            self.status_label.text = f"❌ 播放失败: {str(e)}"
            print("Error:", e)
        finally:
            widget.enabled = True

    def save_video(self, widget):
        if getattr(self, 'current_video_url', None) is None:
            self.status_label.text = "⚠️ 请先播放一个视频"
            return
            
        self.status_label.text = "⏳ 正在保存到相册..."
        
        try:
            from android.app import DownloadManager
            from android.net import Uri
            from android.os import Environment
            from android.content import Context
            from android import Manifest
            from android.content.pm import PackageManager
            from androidx.core.content import ContextCompat
            from androidx.core.app import ActivityCompat
            import toga
            import time
            
            # 使用 Toga 获取 Android Activity Context
            activity = toga.App.app._impl.native
            
            # 动态请求存储权限 (兼容旧版 Android 和特定机型)
            if ContextCompat.checkSelfPermission(activity, Manifest.permission.WRITE_EXTERNAL_STORAGE) != PackageManager.PERMISSION_GRANTED:
                ActivityCompat.requestPermissions(activity, [Manifest.permission.WRITE_EXTERNAL_STORAGE], 1)
                self.status_label.text = "⚠️ 请在弹出的权限框中允许，然后重新点击保存！"
                return

            download_manager = activity.getSystemService(Context.DOWNLOAD_SERVICE)
            
            # 解析 URL
            uri = Uri.parse(self.current_video_url)
            request = DownloadManager.Request(uri)
            
            # 生成安全的文件名
            file_name = f"video_{int(time.time())}.mp4"
            
            request.setTitle(file_name)
            request.setDescription("正在保存到系统相册...")
            # 下载完成时在通知栏显示
            request.setNotificationVisibility(DownloadManager.Request.VISIBILITY_VISIBLE_NOTIFY_COMPLETED)
            # 存入 Movies 文件夹，图库会自动扫描
            request.setDestinationInExternalPublicDir(Environment.DIRECTORY_MOVIES, file_name)
            
            # 加入下载队列
            download_manager.enqueue(request)
            
            self.status_label.text = "✅ 视频已加入下载队列，请下拉通知栏查看！"
            
        except Exception as e:
            import traceback
            traceback.print_exc()
            self.status_label.text = f"❌ 保存失败: {str(e)}"

def main():
    return DeviceInfoApp()