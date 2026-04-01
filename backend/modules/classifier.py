# 差评分类与高频标注模块

import sys
import os
import pandas as pd

# 添加上级目录到Python路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from modules.doubao_api import call_doubao_api

def classify_bad_reviews(reviews):
    """
    对差评进行自动分类
    
    Args:
        reviews (List[Dict]): 包含差评内容的结构化列表，每个字典包含content字段
    
    Returns:
        List[Dict]: 带分类标注的结构化列表，每个字典新增category字段
    """
    try:
        # 检查输入格式
        if not isinstance(reviews, list):
            return "错误: 输入必须是列表格式"
        
        if not reviews:
            return []
        
        # 分类类别
        categories = ["产品质量", "物流", "客服", "恶意差评"]
        
        # 对每条差评进行分类
        classified_reviews = []
        for review in reviews:
            if not isinstance(review, dict) or "content" not in review:
                continue
            
            content = review["content"]
            
            # 构建分类提示词
            prompt = f"请将以下差评分类到以下类别之一：产品质量、物流、客服、恶意差评。只返回类别名称，不要返回其他内容。\n\n差评内容：{content}"
            
            # 调用豆包API进行分类
            category = call_doubao_api(prompt)
            
            # 确保分类结果在有效范围内
            if category not in categories:
                # 如果分类结果不在有效范围内，默认分类为产品质量
                category = "产品质量"
            
            # 添加分类字段
            classified_review = review.copy()
            classified_review["category"] = category
            classified_reviews.append(classified_review)
        
        return classified_reviews
    except Exception as e:
        return f"错误: 分类失败 - {str(e)}"

def mark_high_frequency(reviews):
    """
    标注高频问题
    
    Args:
        reviews (List[Dict]): 带分类标注的结构化列表
    
    Returns:
        List[Dict]: 带高频问题标注的结构化列表，新增is_high_frequency和high_frequency_rank字段
    """
    try:
        # 检查输入格式
        if not isinstance(reviews, list):
            return "错误: 输入必须是列表格式"
        
        if not reviews:
            return []
        
        # 统计每个差评内容的出现次数
        content_counts = {}
        for review in reviews:
            if "content" in review:
                content = review["content"]
                if content in content_counts:
                    content_counts[content] += 1
                else:
                    content_counts[content] = 1
        
        # 按出现次数降序排序
        sorted_contents = sorted(content_counts.items(), key=lambda x: x[1], reverse=True)
        
        # 标注高频问题
        marked_reviews = []
        for review in reviews:
            marked_review = review.copy()
            content = review.get("content", "")
            count = content_counts.get(content, 0)
            
            # 标注是否为高频问题
            is_high_frequency = count >= 3
            marked_review["is_high_frequency"] = is_high_frequency
            
            # 标注高频问题排名
            high_frequency_rank = 0
            if is_high_frequency:
                # 查找排名
                for i, (c, _) in enumerate(sorted_contents[:3]):
                    if c == content:
                        high_frequency_rank = i + 1
                        break
            marked_review["high_frequency_rank"] = high_frequency_rank
            
            marked_reviews.append(marked_review)
        
        return marked_reviews
    except Exception as e:
        return f"错误: 高频问题标注失败 - {str(e)}"

def process_bad_reviews(reviews):
    """
    处理差评：分类 + 高频问题标注
    
    Args:
        reviews (List[Dict]): 包含差评内容的结构化列表
    
    Returns:
        List[Dict]: 带分类和高频问题标注的结构化列表
    """
    try:
        # 首先进行分类
        classified_reviews = classify_bad_reviews(reviews)
        
        # 检查分类结果
        if isinstance(classified_reviews, str) and classified_reviews.startswith("错误"):
            return classified_reviews
        
        # 然后进行高频问题标注
        marked_reviews = mark_high_frequency(classified_reviews)
        
        # 检查标注结果
        if isinstance(marked_reviews, str) and marked_reviews.startswith("错误"):
            return marked_reviews
        
        return marked_reviews
    except Exception as e:
        return f"错误: 处理差评失败 - {str(e)}"

if __name__ == "__main__":
    # 测试代码
    print("测试差评分类与高频标注模块...")
    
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
    
    # 处理差评
    result = process_bad_reviews(test_reviews)
    
    # 打印结果
    print("\n处理结果:")
    for i, review in enumerate(result):
        print(f"\n第{i+1}条:")
        print(f"内容: {review.get('content')}")
        print(f"分类: {review.get('category')}")
        print(f"是否高频: {review.get('is_high_frequency')}")
        print(f"高频排名: {review.get('high_frequency_rank')}")