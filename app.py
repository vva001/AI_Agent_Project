from flask import Flask, render_template, request
from dotenv import load_dotenv
from agent import generate_abstract # 从我们的agent模块导入函数

# 启动时加载 .env 文件中的环境变量
load_dotenv()

app = Flask(__name__)

# 定义网站的根目录("/")，当用户访问主页时，显示 index.html
@app.route('/')
def home():
    return render_template('index.html')

# 定义处理表单提交的路径("/generate")
@app.route('/generate', methods=['POST'])
def generate():
    # 从用户提交的表单中获取'topic'字段的内容
    topic = request.form['topic']
    
    # 直接调用agent中的函数来获取结果
    result = generate_abstract(topic) 
    
    # 将用户输入的主题和AI返回的结果，一起传递给网页模板进行显示
    return render_template('index.html', topic=topic, result=result)

# 确保直接运行这个python文件时，启动Web服务
if __name__ == '__main__':
    app.run(debug=True)