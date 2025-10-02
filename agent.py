import os
from openai import OpenAI

# 尝试初始化OpenAI客户端
# 如果.env文件中没有设置API Key，这里会报错，我们在函数中处理这种情况
try:
    client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
except TypeError:
    client = None

def generate_abstract(topic: str) -> str:
    """
    根据给定的主题，调用OpenAI API生成一段论文摘要。
    :param topic: 用户输入的研究主题
    :return: AI生成的文git status本内容或错误信息
    """
    if not client:
        return "错误：OpenAI API Key 未配置，请检查您的 .env 文件。"

    # 对用户输入做一点简单的校验
    if not topic or not isinstance(topic, str) or len(topic.strip()) == 0:
        return "错误：输入的主题不能为空。"

    prompt = f"请你扮演一位海洋科学领域的科研助理，针对研究主题“{topic}”，为我生成一段约150字的科研论文摘要或研究思路。"
    
    try:
        chat_completion = client.chat.com.pletions.create(
            messages=[
                {"role": "user", "content": prompt}
            ],
            model="gpt-3.5-turbo",
        )
        return chat_completion.choices[0].message.content
    except Exception as e:
        # 更具体的错误处理，将错误信息返回给用户
        return f"请求API时发生错误: {e}"