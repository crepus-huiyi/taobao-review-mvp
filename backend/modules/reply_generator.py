# 话术生成模块 - 针对差评生成定制化回复话术

import sys
import os

# 添加上级目录到Python路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from modules.doubao_api import call_doubao_api

def generate_reply(review):
    """
    针对单条差评生成定制化回复话术
    
    Args:
        review (Dict): 单条差评数据，必须包含content和category字段
    
    Returns:
        str: 生成的回复话术字符串
    """
    try:
        # 检查输入格式
        if not isinstance(review, dict):
            return "错误: 输入必须是字典格式"
        
        if "content" not in review:
            return "错误: 输入字典缺少content字段"
        
        if "category" not in review:
            return "错误: 输入字典缺少category字段"
        
        # 提取差评内容和分类
        content = review["content"]
        category = review["category"]
        
        # 构建prompt模板
        prompt = f"请为以下服饰类产品的差评生成一条符合淘宝平台规则的回复话术。\n\n要求：\n1. 100%符合淘宝平台规则，无违规敏感词、无引导脱离平台交易内容\n2. 100%匹配差评分类，服饰品类专属问题（面料、尺码、掉色、起球等）必须有定制化内容，无通用套话\n3. 必须包含「歉意安抚+问题回应+解决方案」3个核心要素，缺一不可\n4. 语言高情商，语气友好，体现专业服务态度\n5. 回复长度适中，避免过长\n\n差评分类：{category}\n差评内容：{content}\n\n请直接输出回复话术，不要添加任何其他内容。"
        
        # 调用豆包API生成回复
        reply = call_doubao_api(prompt)
        
        # 检查回复是否为空
        if not reply or reply.strip() == "":
            return "错误: 生成回复失败，请重试"
        
        return reply
    except Exception as e:
        return f"错误: 生成回复失败 - {str(e)}"

if __name__ == "__main__":
    # 测试代码
    print("测试话术生成模块...")
    
    # 测试用例1: 产品质量问题
    test_review1 = {
        "content": "这个衣服质量太差了，穿了一次就起球了，面料也很粗糙",
        "category": "产品质量"
    }
    
    # 测试用例2: 物流问题
    test_review2 = {
        "content": "物流太慢了，等了一个星期才到货，衣服都赶不上穿了",
        "category": "物流"
    }
    
    # 测试用例3: 客服问题
    test_review3 = {
        "content": "客服态度不好，问了半天都不回复，服务太差了",
        "category": "客服"
    }
    
    # 测试用例4: 恶意差评
    test_review4 = {
        "content": "恶意差评，根本没买过产品，纯粹是同行抹黑",
        "category": "恶意差评"
    }
    
    # 测试生成回复
    test_cases = [test_review1, test_review2, test_review3, test_review4]
    
    for i, test_review in enumerate(test_cases):
        print(f"\n测试用例{i+1} - {test_review['category']}:")
        print(f"差评内容: {test_review['content']}")
        reply = generate_reply(test_review)
        print(f"生成回复: {reply}")