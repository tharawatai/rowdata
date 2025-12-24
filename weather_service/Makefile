.PHONY: help build up down restart logs test clean

help: ## عرض المساعدة
	@echo "الأوامر المتاحة:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2}'

build: ## بناء صورة Docker
	docker-compose build

up: ## تشغيل الخدمة
	docker-compose up -d

down: ## إيقاف الخدمة
	docker-compose down

restart: ## إعادة تشغيل الخدمة
	docker-compose restart

logs: ## عرض السجلات
	docker-compose logs -f

test: ## تشغيل الاختبارات
	pytest tests/

clean: ## تنظيف الملفات المؤقتة
	find . -type d -name __pycache__ -exec rm -r {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete

dev: ## تشغيل في وضع التطوير (محلي)
	uvicorn app.main:app --reload --host 0.0.0.0 --port 4499

install: ## تثبيت المكتبات
	pip install -r requirements.txt

