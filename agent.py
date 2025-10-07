import os
from zhipuai import ZhipuAI

# --- 初始化客户端的部分保持不变 ---
try:
    client = ZhipuAI(api_key=os.environ.get("ZHIPUAI_API_KEY"))
except Exception:
    client = None

# ▼▼▼ 函数现在接收一个 "messages" 列表 ▼▼▼
def generate_abstract(messages: list):
    """
    根据给定的完整对话历史，以“流”的形式调用智谱AI GLM模型。
    """
    if not client:
        yield "错误：智谱AI API Key 未配置，请检查您的 .env 文件。"
        return # 使用 return 来结束生成器函数

    if not messages:
        yield "错误：对话历史不能为空。"
        return
    
    # ▼▼▼ 不再需要自己构造 prompt，直接使用 messages ▼▼▼
    try:
        response = client.chat.completions.create(
            model="glm-4",
            messages=messages, # 直接将前端传来的完整对话历史传给AI
            stream=True,
        )
        
        # 遍历API返回的数据流并“产出”文字块
        for chunk in response:
            content = chunk.choices[0].delta.content
            if content:
                yield content

    except Exception as e:
        print(f"--- ERROR in agent.py: {e} ---") # 在终端打印详细错误以供调试
        yield f"请求智谱AI API时发生错误。"