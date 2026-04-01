# 大模型调用模块 - 封装豆包API的统一调用方法

import time
import requests
import sys
import os

# 添加上级目录到Python路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import API_KEY, MODEL_NAME, API_TIMEOUT, API_RETRY_COUNT

# 豆包API端点
API_URL = "https://ark.cn-beijing.volces.com/api/v3/chat/completions"

def call_doubao_api(prompt):
    """
    调用豆包API获取回复
    
    Args:
        prompt (str): 用户提示词
    
    Returns:
        str: 大模型返回的纯文本结果
    """
    # 构建请求头
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {API_KEY}"
    }
    
    # 构建请求体
    payload = {
        "model": MODEL_NAME,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": 0.7,
        "max_tokens": 1000
    }
    
    # 重试机制
    for retry in range(API_RETRY_COUNT + 1):
        try:
            # 发送请求，设置超时
            response = requests.post(
                API_URL,
                headers=headers,
                json=payload,
                timeout=API_TIMEOUT
            )
            
            # 检查响应状态码
            if response.status_code == 200:
                # 解析响应
                result = response.json()
                # 提取生成的文本
                return result["choices"][0]["message"]["content"]
            else:
                # 处理API错误
                error_msg = f"API调用失败，状态码: {response.status_code}"
                if retry < API_RETRY_COUNT:
                    print(f"{error_msg}，正在重试... (第{retry+1}次)")
                    time.sleep(1)  # 等待1秒后重试
                    continue
                else:
                    return f"错误: {error_msg}"
        except requests.exceptions.Timeout:
            # 处理超时
            error_msg = "API调用超时"
            if retry < API_RETRY_COUNT:
                print(f"{error_msg}，正在重试... (第{retry+1}次)")
                time.sleep(1)  # 等待1秒后重试
                continue
            else:
                return f"错误: {error_msg}"
        except requests.exceptions.RequestException as e:
            # 处理其他网络异常
            error_msg = f"网络请求异常: {str(e)}"
            if retry < API_RETRY_COUNT:
                print(f"{error_msg}，正在重试... (第{retry+1}次)")
                time.sleep(1)  # 等待1秒后重试
                continue
            else:
                return f"错误: {error_msg}"
        except Exception as e:
            # 处理其他未知异常
            return f"错误: 未知错误 - {str(e)}"

if __name__ == "__main__":
    # 测试代码
    test_prompt = "你好，请介绍一下你自己"
    result = call_doubao_api(test_prompt)
    print("测试结果:")
    print(result)