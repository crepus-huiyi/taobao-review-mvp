# 测试数据导入解析模块

import sys
import os
import pandas as pd

# 添加上级目录到Python路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from modules.data_parser import parse_excel, parse_text

# 测试文本解析
def test_text_parse():
    """
    测试文本解析功能
    """
    print("测试文本解析功能...")
    
    # 测试用例1: 正常文本
    test_text1 = """这个产品质量太差了，用了两天就坏了

物流太慢了，等了一个星期才到货
客服态度不好，爱答不理的

恶意差评，根本没买过产品
其他问题，反正就是不满意"""
    
    result1 = parse_text(test_text1)
    print("\n测试用例1 - 正常文本:")
    print(f"解析结果: {result1}")
    print(f"解析条数: {len(result1)}")
    
    # 测试用例2: 空文本
    test_text2 = ""
    result2 = parse_text(test_text2)
    print("\n测试用例2 - 空文本:")
    print(f"解析结果: {result2}")
    
    # 测试用例3: 只有空白字符
    test_text3 = "   \n\n  \t  \n"
    result3 = parse_text(test_text3)
    print("\n测试用例3 - 只有空白字符:")
    print(f"解析结果: {result3}")
    
    # 测试用例4: 非字符串输入
    test_text4 = 123
    result4 = parse_text(test_text4)
    print("\n测试用例4 - 非字符串输入:")
    print(f"解析结果: {result4}")

# 创建测试Excel文件
def create_test_excel():
    """
    创建测试用的Excel文件
    """
    # 确保test文件夹存在
    test_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'test')
    if not os.path.exists(test_dir):
        os.makedirs(test_dir)
    
    data = {
        '差评内容': [
            '这个产品质量太差了，用了两天就坏了',
            '物流太慢了，等了一个星期才到货',
            '客服态度不好，爱答不理的',
            None,  # 空值
            '   ',  # 空白字符
            '其他问题，反正就是不满意'
        ],
        '其他列': [1, 2, 3, 4, 5, 6]  # 其他列，应该被忽略
    }
    
    df = pd.DataFrame(data)
    excel_path = os.path.join(test_dir, 'test_reviews.xlsx')
    df.to_excel(excel_path, index=False)
    print(f"\n创建测试Excel文件: {excel_path}")
    return excel_path

# 测试Excel解析
def test_excel_parse():
    """
    测试Excel解析功能
    """
    print("\n测试Excel解析功能...")
    
    # 创建测试Excel文件
    excel_path = create_test_excel()
    
    # 测试用例1: 正常Excel文件
    if os.path.exists(excel_path):
        result1 = parse_excel(excel_path)
        print("\n测试用例1 - 正常Excel文件:")
        print(f"解析结果: {result1}")
        print(f"解析条数: {len(result1)}")
    else:
        print("\n测试用例1 - 正常Excel文件: 文件不存在")
    
    # 测试用例2: 不存在的文件
    result2 = parse_excel('test/non_existent_file.xlsx')
    print("\n测试用例2 - 不存在的文件:")
    print(f"解析结果: {result2}")
    
    # 测试用例3: 非Excel文件
    # 创建一个文本文件
    test_file_path = 'test/test.txt'
    with open(test_file_path, 'w', encoding='utf-8') as f:
        f.write('这不是Excel文件')
    
    result3 = parse_excel(test_file_path)
    print("\n测试用例3 - 非Excel文件:")
    print(f"解析结果: {result3}")
    
    # 清理测试文件
    if os.path.exists(test_file_path):
        os.remove(test_file_path)
    if os.path.exists(excel_path):
        os.remove(excel_path)
        print(f"\n清理测试Excel文件: {excel_path}")

if __name__ == "__main__":
    # 运行测试
    test_text_parse()
    test_excel_parse()
    
    print("\n测试完成！")