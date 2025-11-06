# 1. base image
FROM python:3.10-slim

# 2. set working directory
WORKDIR /app

# 3. copy dependency lists first (helps caching)
COPY requirements.txt .

# 4. install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 5. copy app source
COPY app.py .

# 6. container listens on 5000
EXPOSE 5000

# 7. default command
CMD ["python", "app.py"]
