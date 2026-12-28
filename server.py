import http.server
import socketserver
import webbrowser
import os
import sys
import threading
from functools import partial

PORT = 8000

# 切换到 BAT 所在目录，保证能找到 index.html
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE_DIR)

Handler = partial(
    http.server.SimpleHTTPRequestHandler,
    directory=BASE_DIR
)

class ReusableTCPServer(socketserver.TCPServer):
    allow_reuse_address = True

def open_browser():
    url = f"http://127.0.0.1:{PORT}"
    print(f"正在打开：{url}")
    webbrowser.open(url)

if __name__ == "__main__":
    try:
        with ReusableTCPServer(("127.0.0.1", PORT), Handler) as httpd:
            print("=" * 50)
            print("本地音视频播放器已启动")
            print(f"访问地址：http://127.0.0.1:{PORT}")
            print("关闭服务器：直接关闭这个黑色窗口")
            print("=" * 50)

            threading.Timer(1.0, open_browser).start()
            httpd.serve_forever()

    except OSError as e:
        print(f"启动失败：端口 {PORT} 可能已经被占用。")
        print("请关闭其他占用该端口的程序，或修改 server.py 里的 PORT。")
        input("按回车键退出...")
        sys.exit(1)
