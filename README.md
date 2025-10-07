# 🤖 AI 文档总结与聊天机器人

![Language](https://img.shields.io/badge/Language-Python-blue.svg)
![Framework](https://img.shields.io/badge/Framework-Flask-orange.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

这是一个基于 Python (Flask) 和原生 JavaScript 构建的全栈AI Web应用。它不仅是一个支持上下文多轮对话的智能聊天机器人，还具备上传 `.txt` 文本文档并进行智能总结的强大功能。项目集成了智谱AI的 `glm-4` 大语言模型，并通过流式响应（Streaming）技术，提供了媲美主流AI产品的实时交互体验。

这个项目是我为了深入学习和实践AI应用工程、前后端分离架构以及专业开发流程（如版本控制、单元测试）而独立完成的作品。

---

## ✨ 主要功能 (Features)

* **实时流式响应**：AI的回答像打字机一样逐字显示，提供流畅的实时交互。
* **上下文感知**：支持多轮对话，AI能够理解之前的对话内容。
* **文档智能总结**：支持上传 `.txt` 格式的文本文档，并由AI进行归纳总结。
* **异步前端**：使用 AJAX/Fetch 技术，实现无需刷新页面的现代化Web体验。
* **模块化后端**：将Web服务 (`app.py`) 与AI核心逻辑 (`agent.py`) 分离，结构清晰。
* **单元测试覆盖**：使用 `pytest` 为核心逻辑编写单元测试，保障代码质量和稳定性。
* **安全配置**：通过 `.env` 文件安全管理API密钥。

---

## 🛠️ 技术栈 (Technology Stack)

* **后端 (Backend)**: Python, Flask
* **前端 (Frontend)**: HTML, CSS, JavaScript (原生)
* **AI 模型 (AI Model)**: 智谱AI (Zhipu AI) GLM-4
* **测试 (Testing)**: Pytest
* **开发工具 (Tools)**: VS Code, Git, venv

---

## 🚀 本地部署与运行 (Setup and Usage)

请按照以下步骤在您的本地环境中运行本项目。

1.  **克隆仓库**
    ```bash
    # git clone (https://github.com/vva001/AI_Agent_Project)
    cd ai-agent-project
    ```

2.  **创建并激活虚拟环境**
    ```bash
    python -m venv venv
    # Windows
    .\venv\Scripts\activate
    # macOS / Linux
    source venv/bin/activate
    ```

3.  **安装项目依赖**
    ```bash
    pip install -r requirements.txt
    ```

4.  **设置环境变量**
    * 在项目根目录下，创建一个名为 `.env` 的文件。
    * 在文件中添加您的智谱AI API Key，格式如下：
    ```
    ZHIPUAI_API_KEY="xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
    ```

5.  **启动应用**
    ```bash
    flask run
    ```
    启动后，在浏览器中访问 `http://127.0.0.1:5000` 即可。

6.  **(可选) 运行测试**
    ```bash
    pytest
    ```
---

## 📜 许可证 (License)

本项目采用 [MIT](https://choosealicense.com/licenses/mit/) 许可证。