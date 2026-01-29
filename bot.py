#!/usr/bin/env python3
"""
Silly Tavern 风格的智能回复机器人
支持预设、正则表达式和API调用
"""

import re
import json
import requests
import time
from typing import Dict, List, Callable, Any
from datetime import datetime

class SillyBot:
    def __init__(self):
        self.presets = {}  # 预设回复
        self.regex_rules = []  # 正则规则
        self.apis = {}  # API接口
        self.context = {}  # 对话上下文
        
    def add_preset(self, keyword: str, response: str):
        """添加预设回复"""
        self.presets[keyword.lower()] = response
        
    def add_regex_rule(self, pattern: str, callback: Callable[[re.Match], str]):
        """添加正则规则"""
        self.regex_rules.append((re.compile(pattern, re.IGNORECASE), callback))
        
    def add_api(self, name: str, url: str, method: str = "GET", headers: dict = None):
        """添加API接口"""
        self.apis[name] = {
            "url": url,
            "method": method.upper(),
            "headers": headers or {}
        }
        
    def call_api(self, api_name: str, **kwargs) -> Any:
        """调用API"""
        if api_name not in self.apis:
            return f"API '{api_name}' not found"
            
        api_info = self.apis[api_name]
        try:
            if api_info["method"] == "GET":
                response = requests.get(api_info["url"], headers=api_info["headers"], params=kwargs)
            elif api_info["method"] == "POST":
                response = requests.post(api_info["url"], headers=api_info["headers"], json=kwargs)
            else:
                return f"Unsupported method: {api_info['method']}"
                
            return response.json() if response.headers.get('content-type', '').startswith('application/json') else response.text
        except Exception as e:
            return f"API call failed: {str(e)}"
    
    def process_message(self, message: str) -> str:
        """处理消息"""
        message_lower = message.lower()
        
        # 检查预设关键词
        for keyword, response in self.presets.items():
            if keyword in message_lower:
                return response
                
        # 检查正则规则
        for pattern, callback in self.regex_rules:
            match = pattern.search(message)
            if match:
                return callback(match)
                
        # 默认回复
        return "我不太明白你说的，但听起来很有趣！"
    
    def load_config(self, config_file: str):
        """从配置文件加载规则"""
        try:
            with open(config_file, 'r', encoding='utf-8') as f:
                config = json.load(f)
                
            # 加载预设
            for preset in config.get("presets", []):
                self.add_preset(preset["keyword"], preset["response"])
                
            # 加载正则规则
            for regex_rule in config.get("regex_rules", []):
                def make_callback(template):
                    def callback(match):
                        # 简单的模板替换
                        result = template
                        for i, group in enumerate(match.groups(), 1):
                            result = result.replace(f"{{group{i}}}", group or "")
                        return result
                    return callback
                
                self.add_regex_rule(regex_rule["pattern"], make_callback(regex_rule["response"]))
                
            # 加载API
            for api in config.get("apis", []):
                self.add_api(api["name"], api["url"], api.get("method", "GET"), api.get("headers"))
                
        except FileNotFoundError:
            print(f"Config file {config_file} not found")
        except json.JSONDecodeError:
            print(f"Invalid JSON in {config_file}")

def main():
    bot = SillyBot()
    
    # 添加一些示例预设
    bot.add_preset("你好", "你好啊！欢迎来到醉月酒馆！")
    bot.add_preset("再见", "再见！记得常来坐坐！")
    bot.add_preset("酒", "我们这里有最好的麦芽酒，3铜币一杯！")
    
    # 添加一些示例正则规则
    bot.add_regex_rule(r"天气.*(.*)", lambda m: f"{m.group(1)}的天气我不是很清楚，不过酒馆里永远温暖如春！")
    bot.add_regex_rule(r"(.*)多少钱", lambda m: f"这个嘛...得看您买什么了，酒馆的东西都是明码标价的！")
    
    # 示例API（模拟）
    bot.add_api("eth_price", "https://api.binance.com/api/v3/ticker/price?symbol=ETHUSDC", "GET")
    
    print("🍻 醉月酒馆Silly机器人已启动!")
    print("输入 'quit' 退出")
    print("输入 'test' 测试预设和正则")
    
    while True:
        message = input("\n你: ").strip()
        
        if message.lower() == 'quit':
            print("祝你旅途愉快！")
            break
        elif message.lower() == 'test':
            print("机器人: 你好啊！欢迎来到醉月酒馆！")
            print("预设和正则规则已加载")
        else:
            response = bot.process_message(message)
            print(f"机器人: {response}")

if __name__ == "__main__":
    main()