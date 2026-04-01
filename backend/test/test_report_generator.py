# 测试周报表生成模块

import sys
import os

# 添加上级目录到Python路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from modules.report_generator import generate_weekly_report

# 测试周报表生成功能
def test_report_generation():
    """
    测试周报表生成功能
    """
    print("测试周报表生成模块...")
    
    # 测试用例1: 正常数据
    test_reviews1 = [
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
    
    week_str1 = "2026-W13"
    
    report_stats1, excel_bytes1 = generate_weekly_report(test_reviews1, week_str1)
    
    print("\n测试用例1 - 正常数据:")
    print(f"报表周期: {report_stats1['week']}")
    print(f"周差评总量: {report_stats1['total_count']}")
    print(f"分类占比: {report_stats1['category_percentages']}")
    print(f"TOP3高频问题:")
    for problem in report_stats1['top3_problems']:
        print(f"  第{problem['rank']}名: {problem['content']} (出现{problem['count']}次)")
    print(f"优化建议: {report_stats1['optimization_suggestions'][:100]}...")
    
    # 保存Excel文件
    if excel_bytes1:
        with open("test/test_weekly_report.xlsx", "wb") as f:
            f.write(excel_bytes1)
        print("\nExcel报表已保存到 test/test_weekly_report.xlsx")
    
    # 测试用例2: 空列表
    test_reviews2 = []
    week_str2 = "2026-W14"
    
    report_stats2, excel_bytes2 = generate_weekly_report(test_reviews2, week_str2)
    
    print("\n测试用例2 - 空列表:")
    print(f"结果: {report_stats2}")
    
    # 测试用例3: 非列表输入
    test_reviews3 = "不是列表"
    week_str3 = "2026-W15"
    
    report_stats3, excel_bytes3 = generate_weekly_report(test_reviews3, week_str3)
    
    print("\n测试用例3 - 非列表输入:")
    print(f"结果: {report_stats3}")
    
    # 测试用例4: 非字符串周参数
    test_reviews4 = [{"content": "测试", "category": "产品质量"}]
    week_str4 = 123
    
    report_stats4, excel_bytes4 = generate_weekly_report(test_reviews4, week_str4)
    
    print("\n测试用例4 - 非字符串周参数:")
    print(f"结果: {report_stats4}")

if __name__ == "__main__":
    # 运行测试
    test_report_generation()
    print("\n测试完成！")