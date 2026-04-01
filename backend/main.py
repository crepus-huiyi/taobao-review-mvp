# FastAPI入口主文件
# 统一管理API路由、跨域配置、请求响应处理

from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, Response
import uvicorn
import json
import base64

# 导入业务模块
from modules.data_parser import parse_excel, parse_text
from modules.classifier import process_bad_reviews
from modules.reply_generator import generate_reply
from modules.report_generator import generate_weekly_report

# 创建FastAPI应用实例
app = FastAPI(
    title="差评智能处理工具API",
    description="针对淘宝差评的智能处理工具后端API",
    version="1.0.0"
)

# 配置CORS跨域规则，适配本地Vue3前端开发环境
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],  # Vue3默认开发端口
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 全局异常处理
@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """全局异常处理函数，返回标准化的错误响应"""
    # 提取异常信息
    error_message = str(exc)
    
    # 返回标准化的错误响应
    return JSONResponse(
        status_code=500,
        content={
            "code": 500,
            "message": f"服务器内部错误: {error_message}"
        }
    )

# 1. 差评导入与分类接口
@app.post("/api/review/import")
async def import_reviews(
    file: UploadFile = File(None, description="Excel文件"),
    text: str = Form(None, description="纯文本差评，每行一条")
):
    """
    差评导入与分类接口
    支持Excel文件上传和纯文本粘贴两种方式
    """
    # 入参校验
    if not file and not text:
        return JSONResponse(
            status_code=400,
            content={
                "code": 400,
                "message": "请选择Excel文件或输入纯文本差评"
            }
        )
    
    try:
        # 解析数据
        if file:
            # 保存上传的文件
            file_path = f"temp_{file.filename}"
            with open(file_path, "wb") as f:
                f.write(await file.read())
            
            # 解析Excel文件
            result = parse_excel(file_path)
        else:
            # 解析纯文本
            result = parse_text(text)
        
        # 检查解析结果
        if isinstance(result, str):
            # 解析失败，返回错误信息
            return JSONResponse(
                status_code=400,
                content={
                    "code": 400,
                    "message": result
                }
            )
        
        # 对差评进行分类和高频标注
        processed_reviews = process_bad_reviews(result)
        
        # 检查分类结果
        if isinstance(processed_reviews, str):
            # 分类失败，返回错误信息
            return JSONResponse(
                status_code=400,
                content={
                    "code": 400,
                    "message": processed_reviews
                }
            )
        
        # 返回成功响应
        return JSONResponse(
            status_code=200,
            content={
                "code": 200,
                "message": "导入和分类成功",
                "data": processed_reviews
            }
        )
    except Exception as e:
        # 捕获异常，返回错误信息
        return JSONResponse(
            status_code=500,
            content={
                "code": 500,
                "message": f"处理失败: {str(e)}"
            }
        )

# 2. 单条差评话术生成接口
@app.post("/api/reply/generate")
async def generate_reply_api(review: dict):
    """
    单条差评话术生成接口
    接收单条差评的content与category字段
    """
    # 入参校验
    if not review or "content" not in review or "category" not in review:
        return JSONResponse(
            status_code=400,
            content={
                "code": 400,
                "message": "缺少必要字段: content和category"
            }
        )
    
    try:
        # 生成回复话术
        reply = generate_reply(review)
        
        # 检查生成结果
        if isinstance(reply, str) and "错误" in reply:
            # 生成失败，返回错误信息
            return JSONResponse(
                status_code=400,
                content={
                    "code": 400,
                    "message": reply
                }
            )
        
        # 返回成功响应
        return JSONResponse(
            status_code=200,
            content={
                "code": 200,
                "message": "话术生成成功",
                "data": reply
            }
        )
    except Exception as e:
        # 捕获异常，返回错误信息
        return JSONResponse(
            status_code=500,
            content={
                "code": 500,
                "message": f"处理失败: {str(e)}"
            }
        )

# 3. 周报表生成与导出接口
@app.post("/api/report/weekly")
async def generate_weekly_report_api(report_data: dict):
    """
    周报表生成与导出接口
    接收带标注的差评列表与目标自然周参数
    """
    # 入参校验
    if not report_data or "reviews" not in report_data or "week" not in report_data:
        return JSONResponse(
            status_code=400,
            content={
                "code": 400,
                "message": "缺少必要字段: reviews和week"
            }
        )
    
    try:
        # 提取参数
        reviews = report_data["reviews"]
        week = report_data["week"]
        
        # 生成周报表
        report_stats, excel_bytes = generate_weekly_report(reviews, week)
        
        # 检查生成结果
        if isinstance(report_stats, str):
            # 生成失败，返回错误信息
            return JSONResponse(
                status_code=400,
                content={
                    "code": 400,
                    "message": report_stats
                }
            )
        
        # 将Excel字节流转换为Base64编码的字符串
        import base64
        excel_base64 = base64.b64encode(excel_bytes).decode('utf-8')
        
        # 返回报表数据和Excel文件
        return JSONResponse(
            status_code=200,
            content={
                "code": 200,
                "message": "报表生成成功",
                "data": report_stats,
                "excel_file": excel_base64
            }
        )
    except Exception as e:
        # 捕获异常，返回错误信息
        import traceback
        error_trace = traceback.format_exc()
        print(f"周报表生成错误: {error_trace}")
        return JSONResponse(
            status_code=500,
            content={
                "code": 500,
                "message": f"处理失败: {str(e)}"
            }
        )

# 服务启动入口
if __name__ == "__main__":
    """启动FastAPI服务"""
    uvicorn.run(
        "main:app",
        host="0.0.0.0",  # 允许所有主机访问
        port=8000,  # 服务端口
        reload=True  # 开发模式下自动重载
    )
