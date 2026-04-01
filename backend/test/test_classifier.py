# 测试差评分类与高频标注模块

import sys
import os

# 添加上级目录到Python路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from modules.classifier import classify_bad_reviews, mark_high_frequency, process_bad_reviews

# 测试分类功能
def test_classification():
    """
    测试差评分类功能
    """
    print("测试差评分类功能...")
    
    # 测试用例1: 正常数据
    test_reviews1 = [
        {"content": "这个产品质量太差了，用了两天就坏了"},
        {"content": "物流太慢了，等了一个星期才到货"},
        {"content": "客服态度不好，爱答不理的"},
        {"content": "恶意差评，根本没买过产品"}
    ]
    
    result1 = classify_bad_reviews(test_reviews1)
    print("\n测试用例1 - 正常数据:")
    print(f"分类结果: {result1}")
    print(f"分类条数: {len(result1)}")
    
    # 测试用例2: 空列表
    test_reviews2 = []
    result2 = classify_bad_reviews(test_reviews2)
    print("\n测试用例2 - 空列表:")
    print(f"分类结果: {result2}")
    
    # 测试用例3: 非列表输入
    test_reviews3 = "不是列表"
    result3 = classify_bad_reviews(test_reviews3)
    print("\n测试用例3 - 非列表输入:")
    print(f"分类结果: {result3}")

# 测试高频问题标注功能
def test_high_frequency():
    """
    测试高频问题标注功能
    """
    print("\n测试高频问题标注功能...")
    
    # 测试数据
    test_reviews = [
        {"content": "这个产品质量太差了，用了两天就坏了", "category": "产品质量"},
        {"content": "物流太慢了，等了一个星期才到货", "category": "物流"},
        {"content": "客服态度不好，爱答不理的", "category": "客服"},
        {"content": "恶意差评，根本没买过产品", "category": "恶意差评"},
        {"content": "这个产品质量太差了，用了两天就坏了", "category": "产品质量"},
        {"content": "这个产品质量太差了，用了两天就坏了", "category": "产品质量"},
        {"content": "物流太慢了，等了一个星期才到货", "category": "物流"},
        {"content": "物流太慢了，等了一个星期才到货", "category": "物流"},
        {"content": "物流太慢了，等了一个星期才到货", "category": "物流"},
        {"content": "客服态度不好，爱答不理的", "category": "客服"}
    ]
    
    result = mark_high_frequency(test_reviews)
    print("\n测试用例 - 正常数据:")
    print(f"标注结果: {result}")
    print(f"标注条数: {len(result)}")
    
    # 检查高频问题标注
    high_frequency_count = sum(1 for review in result if review.get('is_high_frequency', False))
    print(f"\n高频问题数量: {high_frequency_count}")

# 测试完整处理流程
def test_full_process():
    """
    测试完整处理流程
    """
    print("\n测试完整处理流程...")
    
    # 测试数据
    test_reviews = [
        {"content": "这个产品质量太差了，用了两天就坏了"},
        {"content": "物流太慢了，等了一个星期才到货"},
        {"content": "客服态度不好，爱答不理的"},
        {"content": "恶意差评，根本没买过产品"},
        {"content": "这个产品质量太差了，用了两天就坏了"},
        {"content": "这个产品质量太差了，用了两天就坏了"},
        {"content": "物流太慢了，等了一个星期才到货"},
        {"content": "物流太慢了，等了一个星期才到货"},
        {"content": "物流太慢了，等了一个星期才到货"},
        {"content": "客服态度不好，爱答不理的"}
    ]
    
    result = process_bad_reviews(test_reviews)
    print("\n测试用例 - 完整处理:")
    
    # 打印详细结果
    for i, review in enumerate(result):
        print(f"\n第{i+1}条:")
        print(f"内容: {review.get('content')}")
        print(f"分类: {review.get('category')}")
        print(f"是否高频: {review.get('is_high_frequency')}")
        print(f"高频排名: {review.get('high_frequency_rank')}")

if __name__ == "__main__":
    # 运行测试
    test_classification()
    test_high_frequency()
    test_full_process()
    
    print("\n测试完成！")