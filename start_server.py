#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
本地测试服务器
用于在本地测试SecurityInterviewX文档站点
"""

import http.server
import socketserver
import os
import json
from pathlib import Path
from urllib.parse import urlparse, parse_qs

# 设置端口
PORT = 8001  # 更改端口为8001

# 获取项目根目录
BASE_DIR = Path(__file__).parent

# 设置静态文件目录
STATIC_DIR = BASE_DIR

class CustomHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(STATIC_DIR), **kwargs)
    
    def end_headers(self):
        # 添加CORS头以支持本地测试
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', '*')
        # 添加缓存控制头
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()
    
    def do_OPTIONS(self):
        self.send_response(200)
        self.end_headers()
    
    def do_GET(self):
        # 如果请求的是根路径，返回docs/index.html
        if self.path == '/' or self.path == '/index.html':
            self.path = '/docs/index.html'
        
        # 处理Markdown文件请求 - 确保返回正确的Content-Type
        if self.path.endswith('.md'):
            self.send_response(200)
            self.send_header('Content-Type', 'text/plain; charset=utf-8')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            # 构建文件路径
            parsed_path = urlparse(self.path)
            file_path = STATIC_DIR / parsed_path.path.lstrip('/')
            
            # 检查文件是否存在
            if file_path.exists() and file_path.is_file():
                try:
                    with open(file_path, 'rb') as file:
                        self.wfile.write(file.read())
                except Exception as e:
                    self.send_error(500, f"Error reading file: {str(e)}")
            else:
                self.send_error(404, f"File not found: {file_path}")
            return
        
        # 对于其他文件，使用默认处理
        return super().do_GET()

def main():
    print(f"正在启动本地测试服务器...")
    print(f"项目根目录: {BASE_DIR}")
    print(f"请在浏览器中访问: http://localhost:{PORT}")
    print(f"按 Ctrl+C 停止服务器")
    
    try:
        with socketserver.TCPServer(("", PORT), CustomHTTPRequestHandler) as httpd:
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n服务器已停止")

if __name__ == "__main__":
    main()