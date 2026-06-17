"""
Application Configuration
"""
import os
from typing import List


class Settings:
    """应用配置"""
    
    # 应用信息
    APP_NAME: str = "PDF XML Generator"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = os.getenv("DEBUG", "false").lower() == "true"
    
    # 环境
    ENVIRONMENT: str = os.getenv("ENVIRONMENT", "development")  # development / production
    
    # 服务配置
    HOST: str = os.getenv("HOST", "0.0.0.0")
    PORT: int = int(os.getenv("PORT", "8000"))
    
    # CORS 配置 - 生产环境限制来源
    @property
    def CORS_ORIGINS(self) -> List[str]:
        if self.ENVIRONMENT == "production":
            # 生产环境：只允许前端域名
            origins = os.getenv("CORS_ORIGINS", "http://localhost:8081")
            return [origin.strip() for origin in origins.split(",")]
        else:
            # 开发环境：允许所有来源
            return ["*"]
    
    # 文件路径
    GENERATED_DIR: str = os.getenv("GENERATED_DIR", "/app/generated")
    FONTS_DIR: str = os.getenv("FONTS_DIR", "/app/fonts")
    TEMPLATES_DIR: str = os.getenv("TEMPLATES_DIR", "/app/templates")
    
    # PDF 配置
    MAX_PDF_PAGES: int = 100
    MAX_XML_SIZE: int = 1024 * 1024  # 1MB
    
    # 日志配置
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    LOG_FORMAT: str = "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"


settings = Settings()
