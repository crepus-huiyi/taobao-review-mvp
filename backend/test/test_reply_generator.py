# 测试话术生成模块

import sys
import os

# 添加上级目录到Python路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from modules.reply_generator import generate_reply

# 测试话术生成功能
def test_reply_generation():
    """
    测试话术生成功能
    """
    print("测试话术生成模块...")
    
    # 测试用例1: 产品质量问题 - 起球问题
    test_review1 = {
        "content": "这个衣服质量太差了，穿了一次就起球了，面料也很粗糙",
        "category": "产品质量"
    }
    
    # 测试用例2: 产品质量问题 - 掉色问题
    test_review2 = {
        "content": "衣服洗了一次就严重掉色，把其他衣服都染色了",
        "category": "产品质量"
    }
    
    # 测试用例3: 产品质量问题 - 尺码问题
    test_review3 = {
        "content": "尺码严重不准，标注的M码实际只有S码大小，穿着特别紧",
        "category": "产品质量"
    }
    
    # 测试用例4: 物流问题
    test_review4 = {
        "content": "物流太慢了，等了一个星期才到货，衣服都赶不上穿了",
        "category": "物流"
    }
    
    # 测试用例5: 客服问题
    test_review5 = {
        "content": "客服态度不好，问了半天都不回复，服务太差了",
        "category": "客服"
    }
    
    # 测试用例6: 恶意差评
    test_review6 = {
        "content": "恶意差评，根本没买过产品，纯粹是同行抹黑",
        "category": "恶意差评"
    }
    
    # 测试用例7: 输入格式错误 - 非字典
    test_review7 = "不是字典"
    
    # 测试用例8: 输入格式错误 - 缺少content字段
    test_review8 = {"category": "产品质量"}
    
    # 测试用例9: 输入格式错误 - 缺少category字段
    test_review9 = {"content": "测试内容"}
    
    # 运行测试用例
    test_cases = [
        (test_review1, "产品质量 - 起球问题"),
        (test_review2, "产品质量 - 掉色问题"),
        (test_review3, "产品质量 - 尺码问题"),
        (test_review4, "物流问题"),
        (test_review5, "客服问题"),
        (test_review6, "恶意差评"),
        (test_review7, "输入格式错误 - 非字典"),
        (test_review8, "输入格式错误 - 缺少content字段"),
        (test_review9, "输入格式错误 - 缺少category字段")
    ]
    
    # 将结果写入文件，避免终端编码问题
    with open("test/reply_test_results.txt", "w", encoding="utf-8") as f:
        f.write("测试话术生成模块结果\n\n")
        
        for i, (test_review, description) in enumerate(test_cases):
            f.write(f"测试用例{i+1} - {description}:\n")
            if isinstance(test_review, dict) and "content" in test_review:
                f.write(f"差评内容: {test_review['content']}\n")
            reply = generate_reply(test_review)
            f.write(f"生成回复: {reply}\n\n")
    
    print("测试完成！结果已写入 test/reply_test_results.txt 文件")

if __name__ == "__main__":
    # 运行测试
    test_reply_generation()
    print("\n测试完成！")