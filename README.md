# 醉月酒馆Silly机器人

一个类似Silly的智能回复机器人，支持预设、正则表达式和API调用。

## 功能特性
- ✅ 预设关键词回复
- ✅ 正则表达式匹配
- ✅ API接口调用
- ✅ 配置文件管理
- ✅ 模块化设计

## 文件结构
```
bot.py          # 主程序
config.json     # 配置文件
README.md       # 说明文档
```

## 配置说明

### 预设 (presets)
```json
{
  "keyword": "关键词",
  "response": "回复内容"
}
```

### 正则规则 (regex_rules)
```json
{
  "pattern": "正则表达式",
  "response": "回复模板，可使用{group1}引用匹配组"
}
```

### API接口 (apis)
```json
{
  "name": "API名称",
  "url": "API地址",
  "method": "GET/POST",
  "headers": "请求头"
}
```

## 使用方法
```bash
python3 bot.py
```

## 扩展功能
- 添加新的预设回复
- 扩展正则匹配规则
- 集成更多API接口