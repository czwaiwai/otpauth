.PHONY: help install run test lint format clean

help: ## 显示帮助信息
	@echo "可用的命令:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2}'

install: ## 安装依赖
	uv sync

run: ## 运行应用
	uv run python src/otpauth/main.py

test: ## 运行测试
	uv run pytest

test-cov: ## 运行测试并生成覆盖率报告
	uv run pytest --cov=src/otpauth --cov-report=html

lint: ## 运行代码检查
	uv run ruff check src/ tests/
	uv run mypy src/

format: ## 格式化代码
	uv run black src/ tests/
	uv run ruff check --fix src/ tests/

clean: ## 清理临时文件
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	rm -rf .pytest_cache
	rm -rf htmlcov
	rm -rf .mypy_cache
	rm -rf .ruff_cache

dev: install ## 设置开发环境
	@echo "开发环境已设置完成"

