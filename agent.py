# agent.py (流式响应版本)
import os
from zhipuai import ZhipuAI

try:
    client = ZhipuAI(api_key=os.environ.get("ZHIPUAI_API_KEY"))
except Exception:
    client = None

def generate_abstract(topic: str):
    """
    根据给定的主题，以“流”的形式调用智谱AI GLM模型。
    这个函数现在是一个“生成器”。
    """
    if not client:
        yield "错误：智谱AI API Key 未配置，请检查您的 .env 文件。"
        return

    if not topic or not isinstance(topic, str) or len(topic.strip()) == 0:
        yield "错误：输入的主题不能为空。"
        return

    prompt = f"请你扮演一位海洋科学领域的科研助理，针对研究主题“{topic}”，为我生成一段约150字的科研论文摘要或研究思路。"

    try:
        # 1. 告诉API我们需要一个流
        response = client.chat.completions.create(
            model="glm-4",
            messages=[
                {"role": "user", "content": prompt},
            ],
            stream=True,
        )
        
        # 2. 遍历API返回的数据流
        for chunk in response:
            # 3. 从每个数据块中提取文字并“产出”
            content = chunk.choices[0].delta.content
            if content:
                yield content

    except Exception as e:
        print(f"--- ERROR in agent.py: {e} ---") # 打印详细错误以供调试
        yield f"请求智谱AI API时发生错误。"