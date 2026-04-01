# 测试大模型调用模块

import sys
import os

# 添加上级目录到Python路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from modules.doubao_api import call_doubao_api

# 测试用例
def test_api_call():
    """
    测试API调用功能
    """
    # 使用英文打印开始信息，避免编码问题
    print("Testing doubao API module...")
    
    # 测试提示词
    test_prompt = "你好，请介绍一下你自己"
    
    try:
        # 调用API
        result = call_doubao_api(test_prompt)
        
        # 验证结果是否为字符串
        if isinstance(result, str):
            # 将结果写入文件，使用UTF-8编码
            with open("test_result.txt", "w", encoding="utf-8") as f:
                f.write("API调用成功！\n")
                f.write("返回结果:\n")
                f.write(result)
            
            print("Test completed successfully! Result written to test_result.txt")
            print("You can check the file for the full Chinese response.")
            return True
        else:
            print("Test failed: API returned non-string result")
            return False
    except Exception as e:
        print(f"Test failed: {str(e)}")
        return False

if __name__ == "__main__":
    # 运行测试
    test_api_call()