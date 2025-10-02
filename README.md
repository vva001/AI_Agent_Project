# AI 科研论文摘要生成器

这是一个基于 Flask 和 OpenAI API 构建的 Web 应用。用户可以输入一个科研主题，应用会调用大语言模型（GPT-3.5-Turbo）动态生成一段相关的论文摘要或研究思路。

这个项目是我为了学习和实践后端技术、API集成以及前端交互而创建的个人作品。

---

## 🚀 应用截图


![[example.jpg]]


---

## ✨ 主要功能

* 用户可以通过网页界面输入任意研究主题。
* 前端包含加载状态，提升用户体验，防止重复提交。
* 后端通过 API 调用 OpenAI 的 `gpt-3.5-turbo` 模型。
* 实现了后端AI逻辑与前端Web服务的模块化分离。
* 通过环境变量 `.env` 文件安全管理 API Key。

---

## 🛠️ 技术栈

* **后端**: Python, Flask
* **AI模型**: OpenAI GPT-3.5-Turbo API
* **前端**: HTML, CSS, JavaScript
* **开发工具**: VS Code, Git
* **Python环境**: venv, pip

---

## 本地部署与运行指南

请按照以下步骤在您的本地环境中运行本项目。

1.  **克隆仓库**
    ```bash
    git clone [请在这里粘贴您自己的GitHub仓库HTTPS链接]
    cd ai_agent_project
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
    * 在文件中添加您的 OpenAI API Key，格式如下：
    ```
    OPENAI_API_KEY="sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
    ```

5.  **启动应用**
    ```bash
    flask run
    ```
    启动后，在浏览器中访问 `http://127.0.0.1:5000` 即可。