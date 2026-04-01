# 测试配置模块

# 导入配置模块
from config import API_KEY, MODEL_NAME, API_TIMEOUT, API_RETRY_COUNT, BAD_REVIEW_CATEGORIES

# 测试配置项是否正确导入
print("测试配置模块导入...")
print(f"API_KEY: {API_KEY}")
print(f"MODEL_NAME: {MODEL_NAME}")
print(f"API_TIMEOUT: {API_TIMEOUT}")
print(f"API_RETRY_COUNT: {API_RETRY_COUNT}")
print(f"BAD_REVIEW_CATEGORIES: {BAD_REVIEW_CATEGORIES}")

# 验证配置项类型
print("\n验证配置项类型...")
print(f"API_KEY 类型: {type(API_KEY)}")
print(f"MODEL_NAME 类型: {type(MODEL_NAME)}")
print(f"API_TIMEOUT 类型: {type(API_TIMEOUT)}")
print(f"API_RETRY_COUNT 类型: {type(API_RETRY_COUNT)}")
print(f"BAD_REVIEW_CATEGORIES 类型: {type(BAD_REVIEW_CATEGORIES)}")

# 验证配置项值
print("\n验证配置项值...")
print(f"API_KEY 是否为字符串: {isinstance(API_KEY, str)}")
print(f"MODEL_NAME 是否为字符串: {isinstance(MODEL_NAME, str)}")
print(f"API_TIMEOUT 是否为整数: {isinstance(API_TIMEOUT, int)}")
print(f"API_RETRY_COUNT 是否为整数: {isinstance(API_RETRY_COUNT, int)}")
print(f"BAD_REVIEW_CATEGORIES 是否为列表: {isinstance(BAD_REVIEW_CATEGORIES, list)}")
print(f"BAD_REVIEW_CATEGORIES 长度: {len(BAD_REVIEW_CATEGORIES)}")

print("\n配置模块测试完成！")