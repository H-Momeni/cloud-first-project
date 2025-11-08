# استفاده از ایمیج پایه سبک
FROM python:3.11-slim

# 2. نصب curl برای اجرای healthcheck
# --no-install-recommends باعث می‌شود که نصب سبک‌تر باشد.
RUN apt-get update && apt-get install -y --no-install-recommends curl \
    && rm -rf /var/lib/apt/lists/*

# تنظیم متغیرهای محیطی
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# ایجاد دایرکتوری کاری
WORKDIR /app

# کپی کردن و نصب وابستگی‌ها
COPY app/requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

# کپی کردن کد اپلیکیشن
COPY app/ /app/

# expose کردن پورت اپلیکیشن (برای ارتباط داخلی در داکر)
EXPOSE 8080

# دستور شروع اپلیکیشن
CMD ["python", "app.py"]