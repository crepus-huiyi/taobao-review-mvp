# 周报表生成模块 - 统计差评数据并生成周报表

import sys
import os
import pandas as pd
from io import BytesIO

# 添加上级目录到Python路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from modules.doubao_api import call_doubao_api

def generate_weekly_report(reviews, week_str):
    """
    生成周报表
    
    Args:
        reviews (List[Dict]): 带标注的差评列表
        week_str (str): 目标自然周字符串，如"2026-W13"
    
    Returns:
        tuple: (报表统计Dict, Excel文件字节流)
    """
    try:
        # 检查输入格式
        if not isinstance(reviews, list):
            return "错误: 输入必须是列表格式", None
        
        if not isinstance(week_str, str):
            return "错误: 周字符串必须是字符串格式", None
        
        if not reviews:
            return "错误: 差评数据为空", None
        
        # 统计周差评总量
        total_count = len(reviews)
        
        # 统计4类差评分类占比
        categories = ["产品质量", "物流", "客服", "恶意差评"]
        category_counts = {cat: 0 for cat in categories}
        
        for review in reviews:
            if isinstance(review, dict) and "category" in review:
                cat = review["category"]
                if cat in category_counts:
                    category_counts[cat] += 1
        
        # 计算百分比（精确到整数）
        category_percentages = {}
        for cat in categories:
            if total_count > 0:
                percentage = round((category_counts[cat] / total_count) * 100)
                category_percentages[cat] = percentage
            else:
                category_percentages[cat] = 0
        
        # 统计TOP3高频问题
        content_counts = {}
        for review in reviews:
            if isinstance(review, dict) and "content" in review:
                content = review["content"]
                if content in content_counts:
                    content_counts[content] += 1
                else:
                    content_counts[content] = 1
        
        # 按出现次数降序排序，取TOP3
        sorted_contents = sorted(content_counts.items(), key=lambda x: x[1], reverse=True)
        top3_problems = []
        for i, (content, count) in enumerate(sorted_contents[:3]):
            top3_problems.append({
                "rank": i + 1,
                "content": content,
                "count": count
            })
        
        # 生成优化建议
        optimization_suggestions = generate_optimization_suggestions(top3_problems)
        
        # 构建报表统计Dict
        report_stats = {
            "week": week_str,
            "total_count": total_count,
            "category_percentages": category_percentages,
            "top3_problems": top3_problems,
            "optimization_suggestions": optimization_suggestions
        }
        
        # 生成Excel文件
        excel_bytes = generate_excel_report(report_stats)
        
        return report_stats, excel_bytes
    except Exception as e:
        return f"错误: 生成周报表失败 - {str(e)}", None

def generate_optimization_suggestions(top3_problems):
    """
    基于TOP3高频问题生成优化建议
    
    Args:
        top3_problems (List[Dict]): TOP3高频问题列表
    
    Returns:
        str: 优化建议文本
    """
    try:
        if not top3_problems:
            return "暂无高频问题，无需优化建议"
        
        # 构建问题描述
        problems_text = "\n".join([
            f"第{problem['rank']}名: {problem['content']} (出现{problem['count']}次)"
            for problem in top3_problems
        ])
        
        # 构建prompt
        prompt = f"基于以下服饰类产品的TOP3高频差评问题，生成具体的、可落地的优化建议：\n\n{problems_text}\n\n要求：\n1. 建议必须针对具体问题，无空泛套话\n2. 建议必须100%对应高频问题\n3. 建议必须是服饰品类可落地的具体措施\n4. 语言简洁明了，便于执行\n\n请直接输出优化建议，不要添加任何其他内容。"
        
        # 调用豆包API生成建议
        suggestions = call_doubao_api(prompt)
        
        return suggestions
    except Exception as e:
        return f"生成优化建议失败: {str(e)}"

def generate_excel_report(report_stats):
    """
    生成Excel报表
    
    Args:
        report_stats (Dict): 报表统计数据
    
    Returns:
        bytes: Excel文件字节流
    """
    try:
        # 创建Excel写入器
        output = BytesIO()
        
        # 创建DataFrame
        data = []
        
        # 添加周信息
        data.append(["报表周期", report_stats["week"]])
        data.append([])
        
        # 添加周差评总量
        data.append(["周差评总量", report_stats["total_count"]])
        data.append([])
        
        # 添加分类占比
        data.append(["差评分类占比", ""])
        data.append(["分类", "占比(%)"])
        for cat, percentage in report_stats["category_percentages"].items():
            data.append([cat, percentage])
        data.append([])
        
        # 添加TOP3高频问题
        data.append(["TOP3高频问题", ""])
        data.append(["排名", "问题内容", "出现次数"])
        for problem in report_stats["top3_problems"]:
            data.append([problem["rank"], problem["content"], problem["count"]])
        data.append([])
        
        # 添加优化建议
        data.append(["优化建议", ""])
        data.append([report_stats["optimization_suggestions"]])
        
        # 创建DataFrame
        df = pd.DataFrame(data)
        
        # 写入Excel
        df.to_excel(output, index=False, header=False, engine='openpyxl')
        output.seek(0)
        
        return output.getvalue()
    except Exception as e:
        return None

if __name__ == "__main__":
    # 测试代码
    print("测试周报表生成模块...")
    
    # 测试数据
    test_reviews = [
        {"content": "这个衣服质量太差了，穿了一次就起球了", "category": "产品质量"},
        {"content": "物流太慢了，等了一个星期才到货", "category": "物流"},
        {"content": "客服态度不好，问了半天都不回复", "category": "客服"},
        {"content": "恶意差评，根本没买过产品", "category": "恶意差评"},
        {"content": "这个衣服质量太差了，穿了一次就起球了", "category": "产品质量"},
        {"content": "这个衣服质量太差了，穿了一次就起球了", "category": "产品质量"},
        {"content": "物流太慢了，等了一个星期才到货", "category": "物流"},
        {"content": "物流太慢了，等了一个星期才到货", "category": "物流"},
        {"content": "物流太慢了，等了一个星期才到货", "category": "物流"},
        {"content": "客服态度不好，问了半天都不回复", "category": "客服"}
    ]
    
    # 生成周报表
    week_str = "2026-W13"
    report_stats, excel_bytes = generate_weekly_report(test_reviews, week_str)
    
    # 打印结果
    print(f"\n报表周期: {report_stats['week']}")
    print(f"周差评总量: {report_stats['total_count']}")
    print(f"分类占比: {report_stats['category_percentages']}")
    print(f"TOP3高频问题: {report_stats['top3_problems']}")
    print(f"优化建议: {report_stats['optimization_suggestions'][:100]}...")
    
    # 保存Excel文件
    if excel_bytes:
        with open("test_weekly_report.xlsx", "wb") as f:
            f.write(excel_bytes)
        print("\nExcel报表已保存到 test_weekly_report.xlsx")