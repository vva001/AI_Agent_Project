# app.py (流式响应版本)
from flask import Flask, render_template, request, Response # 1. 导入 Response
from dotenv import load_dotenv
from agent import generate_abstract

load_dotenv()

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    topic = request.form['topic']
    
    # 2. 定义一个“生成器”函数
    def event_stream():
        try:
            # 3. 遍历从 agent.py 获取的文本块流
            for text_chunk in generate_abstract(topic):
                # 4. 将每个文本块直接转发(yield)给浏览器
                yield text_chunk
        except Exception as e:
            print(f"Streaming Error in app.py: {e}")
            yield "抱歉，生成时出现了一个内部错误。"

    # 5. 返回一个流式响应
    return Response(event_stream(), mimetype='text/plain')

if __name__ == '__main__':
    app.run(debug=True)