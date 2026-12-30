# 命令行AI助手v1

基于DeepSeek API的命令行助手，支持多轮对话和工具调用。

## 功能
- 多轮连续对话，记住上下文
- 工具调用：查天气（open-meteo接口）、查时间，AI自动判断调用哪个
- 密钥通过key.txt读取，不写进代码

## 运行
1. 在同目录新建key.txt，填入DeepSeek API密钥
2. 安装依赖：pip install requests
3. 运行：python day7.py