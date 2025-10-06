import os
from zhipuai import ZhipuAI

# 尝试初始化智谱AI客户端
try:
    # 我们从环境变量中读取Key，而不是直接写在代码里
    client = ZhipuAI(api_key=os.environ.get("ZHIPUAI_API_KEY"))
except Exception:
    client = None

def generate_abstract(topic: str) -> str:
    """
    根据给定的主题，调用智谱AI GLM模型生成一段论文摘要。

    """
    if not client:
        return "错误：智谱AI API Key 未配置，请检查您的 .env 文件。"

    if not topic or not isinstance(topic, str) or len(topic.strip()) == 0:
        return "错误：输入的主题不能为空。"

    prompt = f"请你扮演一位海洋科学领域的科研助理，针对研究主题“{topic}”，为我生成一段约150字的科研论文摘要或研究思路。"

    try:
        # 调用智谱AI的API
        response = client.chat.completions.create(
            model="glm-4",  # 或者使用 glm-3-turbo
            messages=[
                {"role": "user", "content": prompt},
            ],
        )
        
        return response.choices[0].message.content
    except Exception as e:
        return f"请求智谱AI API时发生错误: {e}"