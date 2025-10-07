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

if __name__ == '__main__':
    app.run(debug=True)