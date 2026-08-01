# پروژه AVA

این پروژه یک اپ FastAPI با رابط کاربری ساده است که متن شما را به صوت تبدیل می‌کند.

## راه‌اندازی

1. وارد پوشه پروژه شوید:

```powershell
cd C:\Users\DanaPardaz\Desktop\saman
```

2. ساخت محیط مجازی Python:

```powershell
python -m venv .venv
```

3. نصب وابستگی‌ها:

```powershell
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

4. اجرا:

```powershell
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

5. باز کردن مرورگر:

```
http://127.0.0.1:8000
```

## توضیحات

- مسیر `/` صفحه رابط کاربری را نمایش می‌دهد.
- مسیر `POST /api/tts` متن را می‌گیرد و یک فایل MP3 برمی‌گرداند.
- این نسخه از `edge-tts` استفاده می‌کند که از صدای فارسی `fa-IR-DilaraNeural` پشتیبانی می‌کند.

## فایل‌های مرتبط

- `.venv/`
- `__pycache__/`
- `*.pyc`
- `*.pyo`
- `*.pyd`
- `.pytest_cache/`
- `.vscode/`
