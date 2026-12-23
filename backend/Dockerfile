# 1. Start from a ready-made Linux with Python installed
FROM python:3.10-slim

# 2. Make a folder inside the container and work in it
WORKDIR /app

# 3. Copy ONLY the package list first, then install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Now copy all your code
COPY . .

# 5. Tell Docker the app listens on this port
EXPOSE 8000

# 6. The command that starts the app
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]