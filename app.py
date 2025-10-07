import sys
import os

# 将当前文件所在的目录（也就是项目根目录）添加到Python的模块搜索路径中
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from werkzeug.utils import secure_filename
from agent import summarize_text # 导入我们新的总结函数
from flask import Flask, render_template, request, Response
from dotenv import load_dotenv
from agent import generate_abstract

load_dotenv()

app = Flask(__name__)

# 主页路由现在非常简单，只负责提供HTML页面框架
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    # ▼▼▼ 从接收表单数据，改为接收JSON数据 ▼▼▼
    incoming_data = request.get_json()
    # 从JSON中获取 'messages' 列表
    messages = incoming_data.get('messages', [])
    
    def event_stream():
        try:
            # 将完整的 messages 列表传递给 agent
            for text_chunk in generate_abstract(messages):
                yield text_chunk
        except Exception as e:
            print(f"Streaming Error in app.py: {e}")
            yield "抱歉，生成时出现了一个内部错误。"

    return Response(event_stream(), mimetype='text/plain')

# ▼▼▼ 新增一个专门用于处理文件上传的路由 ▼▼▼
@app.route('/summarize-document', methods=['POST'])
def summarize_document():
    # 1. 安全检查：请求中是否包含文件
    if 'document' not in request.files:
        return Response("错误：请求中未找到文件部分", status=400)

    file = request.files['document']
    user_prompt = request.form.get('prompt', '')

    # 2. 安全检查：用户是否真的选择了文件
    if file.filename == '':
        return Response("错误：未选择任何文件", status=400)

    # 3. 核心处理逻辑
    if file and file.filename.endswith('.txt'):
        try:
            # 使用 secure_filename 防止恶意文件名
            filename = secure_filename(file.filename)

            # 读取文件内容，并解码为utf-8文本
            document_text = file.read().decode('utf-8')

            # 定义流式响应
            def event_stream():
                yield from summarize_text(document_text, user_prompt)

            return Response(event_stream(), mimetype='text/plain')

        except Exception as e:
            print(f"Error processing file: {e}")
            return Response(f"处理文件时出错: {e}", status=500)

    return Response("错误：目前只支持 .txt 文件格式", status=400)

if __name__ == '__main__':
    app.run(debug=True)