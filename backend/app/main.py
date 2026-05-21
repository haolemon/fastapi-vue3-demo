from fastapi import FastAPI
from fastapi.openapi.docs import get_swagger_ui_html, get_redoc_html
from app.api.api_v1.api import api_router


app = FastAPI(
    title="FastAPI 入门示例",
    description="这是一个 FastAPI 快速入门项目",
    version="1.0.0",
    docs_url=None,
    redoc_url=None,
)


@app.get("/docs", include_in_schema=False)
async def custom_swagger_ui_html():
    return get_swagger_ui_html(
        openapi_url=app.openapi_url,
        title=app.title + " - Swagger UI",
        swagger_js_url="https://cdn.bootcdn.net/ajax/libs/swagger-ui/5.17.14/swagger-ui-bundle.min.js",
        swagger_css_url="https://cdn.bootcdn.net/ajax/libs/swagger-ui/5.17.14/swagger-ui.min.css",
    )


@app.get("/redoc", include_in_schema=False)
async def custom_redoc_html():
    return get_redoc_html(
        openapi_url=app.openapi_url,
        title=app.title + " - ReDoc",
        redoc_js_url="https://cdn.bootcdn.net/ajax/libs/redoc/2.0.0/redoc.standalone.min.js",
    )


@app.get("/", tags=["首页"])
def read_root():
    return {"status": "ok", "message": "Hello FastAPI!"}


app.include_router(api_router, prefix="/api/v1")
