import sys
import os

# 将当前文件所在的目录（也就是项目根目录）的绝对路径，添加到Python的搜索路径列表的最前面
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import pytest
from unittest.mock import patch, MagicMock # 导入我们需要的“模拟”工具
from agent import generate_abstract # 导入我们要测试的函数

def test_generate_abstract_with_empty_messages():
    """
    测试当传入空消息列表时，函数是否返回错误信息。
    """
    # 1. 准备 (Arrange): 准备一个空的输入
    messages = []

    # 2. 执行 (Act): 调用函数，并用 list() 来“消耗”掉生成器得到所有结果
    result = list(generate_abstract(messages))

    # 3. 断言 (Assert): 检查结果是否符合我们的预期
    assert len(result) == 1 # 我们预期只返回了一条结果
    assert "错误" in result[0] # 我们预期那条结果里包含“错误”两个字

# --- 新增的第二个测试，使用了 @patch ---
@patch('agent.client') # 这是“魔法”：它会暂时把 agent.py 里的 client 替换成一个模拟对象
def test_generate_abstract_happy_path(mock_client):
    """
    测试正常流程，但使用模拟的AI客户端。
    'mock_client' 这个参数就是 @patch 送给我们的那个“道具车”。
    """
    # 1. 准备 (Arrange)
    # 准备一个假的AI返回数据块
    mock_chunk = MagicMock()
    mock_chunk.choices[0].delta.content = "你好"
    
    # 准备第二个假数据块
    mock_chunk_2 = MagicMock()
    mock_chunk_2.choices[0].delta.content = "世界"
    
    # 设定“道具车”的行为：当它的 create 方法被调用时，就返回我们准备好的假数据流
    mock_client.chat.completions.create.return_value = [mock_chunk, mock_chunk_2]
    
    messages = [{"role": "user", "content": "打个招呼"}]

    # 2. 执行 (Act)
    result = list(generate_abstract(messages))

    # 3. 断言 (Assert)
    assert result == ["你好", "世界"] # 检查函数的输出是否和我们预设的一样
    # 确认我们的“道具车”确实被调用了一次
    mock_client.chat.completions.create.assert_called_once()