"""
PDF XML Generator - Main Application
基于XML配置的PDF生成器
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from app.api import router as api_router
from app.core.config import settings
from app.core.logging import setup_logging, get_logger

# 初始化日志
setup_logging()
logger = get_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """应用生命周期管理"""
    # 启动时
    logger.info("=" * 60)
    logger.info("  Startup Success!")
    logger.info("=" * 60)
    logger.info(f"  {settings.APP_NAME} v{settings.APP_VERSION}")
    logger.info(f"  Environment: {settings.ENVIRONMENT}")
    logger.info(f"  Debug: {settings.DEBUG}")
    logger.info("")
    logger.info("  Access URLs:")
    logger.info(f"     - API:     http://localhost:{settings.PORT}")
    logger.info(f"     - Docs:    http://localhost:{settings.PORT}/docs")
    logger.info(f"     - Health:  http://localhost:{settings.PORT}/health")
    logger.info("")
    logger.info("  Frontend: http://localhost:8081")
    logger.info("=" * 60)
    
    yield
    
    # 关闭时
    logger.info("Application shutting down")


# 创建应用
app = FastAPI(
    title=settings.APP_NAME,
    description="基于XML配置的PDF生成器 - 通过灵活的XML配置文件定义PDF的格式和内容",
    version=settings.APP_VERSION,
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
)

# CORS 配置 - 根据环境动态设置
cors_origins = settings.CORS_ORIGINS
logger.info(f"CORS Origins: {cors_origins}")

app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(api_router, prefix="/api")


@app.get("/health")
async def health_check():
    """健康检查接口"""
    return {
        "status": "healthy",
        "service": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "environment": settings.ENVIRONMENT
    }


@app.get("/")
async def root():
    """根路径 - API 信息"""
    return {
        "name": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "description": "基于XML配置的PDF生成器",
        "endpoints": {
            "docs": "/docs",
            "health": "/health",
            "generate": "/api/generate",
            "validate": "/api/validate",
            "templates": "/api/templates"
        }
    }
