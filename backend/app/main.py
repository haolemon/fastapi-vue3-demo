from  fastapi import FastAPI


app = FastAPI(
    title="FastAPI 入门示例",  # 接口文档标题
    description="这是一个 FastAPI 快速入门项目",  # 文档描述
    version="1.0.0"  # 版本号
)

# 定义 GET 接口（路径：/，标签：首页）
@app.get("/", tags=["首页"])
def read_root():
    """首页接口，返回欢迎信息"""
    return {"status": "ok", "message": "Hello FastAPI!"}

# 定义带路径参数的 GET 接口（路径：/items/{item_id}）
@app.get("/items/{item_id}", tags=["商品"])
def read_item(item_id: int, q: str = None):
    """
    获取商品信息
    - item_id: 商品ID（必须为整数）
    - q: 可选查询参数（字符串类型）
    """
    return {"item_id": item_id, "q": q}
