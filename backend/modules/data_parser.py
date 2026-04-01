# 数据导入解析模块 - 解析Excel/手动粘贴的差评文本

import pandas as pd
import os

def parse_excel(file_path):
    """
    解析Excel文件中的差评内容
    
    Args:
        file_path (str): Excel文件路径
    
    Returns:
        List[Dict]: 包含差评内容的结构化列表
    """
    try:
        # 检查文件是否存在
        if not os.path.exists(file_path):
            return f"错误: 文件不存在 - {file_path}"
        
        # 检查文件扩展名
        ext = os.path.splitext(file_path)[1].lower()
        if ext not in ['.xlsx', '.xls']:
            return "错误: 仅支持.xlsx和.xls格式的Excel文件"
        
        # 读取Excel文件
        df = pd.read_excel(file_path)
        
        # 检查是否包含「差评内容」列
        if '差评内容' not in df.columns:
            return "错误: Excel文件中缺少「差评内容」列"
        
        # 提取「差评内容」列，过滤空值
        bad_reviews = []
        for content in df['差评内容']:
            if pd.notna(content):
                # 去除首尾空白字符
                cleaned_content = str(content).strip()
                if cleaned_content:
                    bad_reviews.append({'content': cleaned_content})
        
        return bad_reviews
    except Exception as e:
        return f"错误: 解析Excel文件失败 - {str(e)}"

def parse_text(text):
    """
    解析手动粘贴的纯文本差评
    
    Args:
        text (str): 纯文本差评内容，单条差评独立换行
    
    Returns:
        List[Dict]: 包含差评内容的结构化列表
    """
    try:
        # 检查输入是否为字符串
        if not isinstance(text, str):
            return "错误: 输入必须是字符串"
        
        # 按换行符分割文本
        lines = text.split('\n')
        
        # 过滤空行和无效空白字符
        bad_reviews = []
        for line in lines:
            # 去除首尾空白字符
            cleaned_line = line.strip()
            if cleaned_line:
                bad_reviews.append({'content': cleaned_line})
        
        return bad_reviews
    except Exception as e:
        return f"错误: 解析文本失败 - {str(e)}"

if __name__ == "__main__":
    # 测试代码
    print("测试数据导入解析模块...")
    
    # 测试文本解析
    test_text = """这个产品质量太差了，用了两天就坏了

物流太慢了，等了一个星期才到货
客服态度不好，爱答不理的

恶意差评，根本没买过产品
其他问题，反正就是不满意"""
    
    print("\n测试文本解析:")
    text_result = parse_text(test_text)
    print(text_result)
    
    # 测试Excel解析（需要实际的Excel文件）
    print("\n测试Excel解析:")
    print("请准备包含「差评内容」列的Excel文件进行测试")