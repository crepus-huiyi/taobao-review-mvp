# 测试API接口脚本
import requests
import json
import base64

# API基础URL
BASE_URL = "http://localhost:8000"

# 测试数据
TEST_REVIEWS = [
    {"content": "这个衣服质量太差了，穿了一次就起球了"},
    {"content": "物流太慢了，等了一个星期才到货"},
    {"content": "客服态度不好，问了半天都不回复"},
    {"content": "恶意差评，根本没买过这个东西"}
]

TEST_REVIEW_WITH_CATEGORY = {
    "content": "这个衣服质量太差了，穿了一次就起球了",
    "category": "产品质量"
}

TEST_REPORT_DATA = {
    "reviews": [
        {"content": "这个衣服质量太差了，穿了一次就起球了", "category": "产品质量"},
        {"content": "物流太慢了，等了一个星期才到货", "category": "物流"},
        {"content": "客服态度不好，问了半天都不回复", "category": "客服"},
        {"content": "恶意差评，根本没买过这个东西", "category": "恶意差评"}
    ],
    "week": "2026-W13"
}

def test_import_reviews():
    """测试差评导入与分类接口"""
    print("\n=== 测试差评导入与分类接口 ===")
    
    # 测试纯文本导入
    url = f"{BASE_URL}/api/review/import"
    data = {
        "text": "这个衣服质量太差了，穿了一次就起球了\n物流太慢了，等了一个星期才到货\n客服态度不好，问了半天都不回复"
    }
    
    response = requests.post(url, data=data)
    print(f"状态码: {response.status_code}")
    
    # 将响应结果写入文件
    with open("test_api_results.txt", "a", encoding="utf-8") as f:
        f.write("=== 测试差评导入与分类接口 ===\n")
        f.write(f"状态码: {response.status_code}\n")
        f.write(f"响应内容: {json.dumps(response.json(), ensure_ascii=False)}\n\n")
    
    print("响应内容已写入 test_api_results.txt 文件")

def test_generate_reply():
    """测试单条差评话术生成接口"""
    print("\n=== 测试单条差评话术生成接口 ===")
    
    url = f"{BASE_URL}/api/reply/generate"
    data = TEST_REVIEW_WITH_CATEGORY
    
    response = requests.post(url, json=data)
    print(f"状态码: {response.status_code}")
    
    # 将响应结果写入文件
    with open("test_api_results.txt", "a", encoding="utf-8") as f:
        f.write("=== 测试单条差评话术生成接口 ===\n")
        f.write(f"状态码: {response.status_code}\n")
        f.write(f"响应内容: {json.dumps(response.json(), ensure_ascii=False)}\n\n")
    
    print("响应内容已写入 test_api_results.txt 文件")

def test_generate_weekly_report():
    """测试周报表生成与导出接口"""
    print("\n=== 测试周报表生成与导出接口 ===")
    
    url = f"{BASE_URL}/api/report/weekly"
    data = TEST_REPORT_DATA
    
    response = requests.post(url, json=data)
    print(f"状态码: {response.status_code}")
    
    # 解析响应内容
    response_json = response.json()
    
    # 将响应结果写入文件
    with open("test_api_results.txt", "a", encoding="utf-8") as f:
        f.write("=== 测试周报表生成与导出接口 ===\n")
        f.write(f"状态码: {response.status_code}\n")
        f.write(f"响应内容: {json.dumps(response_json, ensure_ascii=False)}\n\n")
    
    # 检查是否包含Excel文件
    if "excel_file" in response_json and response_json["excel_file"]:
        try:
            # 解码Base64编码的Excel文件
            excel_data = base64.b64decode(response_json["excel_file"])
            # 保存Excel文件
            filename = "test_report.xlsx"
            with open(filename, "wb") as f:
                f.write(excel_data)
            print(f"Excel文件已保存为: {filename}")
        except Exception as e:
            print(f"保存Excel文件失败: {e}")
    
    print("响应内容已写入 test_api_results.txt 文件")

if __name__ == "__main__":
    # 清空测试结果文件
    with open("test_api_results.txt", "w", encoding="utf-8") as f:
        f.write("API接口测试结果\n\n")
    
    print("开始测试API接口...")
    
    # 启动测试
    test_import_reviews()
    test_generate_reply()
    test_generate_weekly_report()
    
    print("\n测试完成！结果已写入 test_api_results.txt 文件")
