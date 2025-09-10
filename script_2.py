# Create deployment configurations and requirements
docker_file = '''FROM python:3.9-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \\
    build-essential \\
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first for better caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create models directory
RUN mkdir -p models

# Expose port
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \\
  CMD curl -f http://localhost:8000/ || exit 1

# Run the application
CMD ["uvicorn", "krishi_sakhi_api:app", "--host", "0.0.0.0", "--port", "8000"]
'''

requirements = '''fastapi==0.104.1
uvicorn[standard]==0.24.0
pydantic==2.5.0
numpy==1.24.3
pandas==2.0.3
scikit-learn==1.3.0
joblib==1.3.2
python-multipart==0.0.6
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4
httpx==0.25.0
aiofiles==23.2.1

# Malayalam NLP dependencies (add when available)
# indic-nlp-library==0.81
# transformers==4.35.0
# torch==2.1.0

# Additional ML dependencies
xgboost==2.0.1
lightgbm==4.1.0

# API documentation
python-markdown==3.5.1

# Monitoring and logging
prometheus-client==0.19.0
structlog==23.2.0

# Database (if needed)
sqlalchemy==2.0.23
alembic==1.12.1

# Redis for caching (if needed)
redis==5.0.1

# Weather API integration
requests==2.31.0

# Image processing (for crop disease detection)
pillow==10.1.0
opencv-python-headless==4.8.1.78
'''

docker_compose = '''version: '3.8'

services:
  krishi-sakhi-api:
    build: .
    ports:
      - "8000:8000"
    environment:
      - ENV=production
      - API_VERSION=1.0.0
      - JWT_SECRET_KEY=your-secret-key-here
      - DATABASE_URL=postgresql://user:password@db:5432/krishisakhi
      - REDIS_URL=redis://redis:6379
    volumes:
      - ./models:/app/models
      - ./logs:/app/logs
    depends_on:
      - db
      - redis
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/"]
      interval: 30s
      timeout: 10s
      retries: 3

  db:
    image: postgres:15
    environment:
      - POSTGRES_DB=krishisakhi
      - POSTGRES_USER=user
      - POSTGRES_PASSWORD=password
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"
    restart: unless-stopped

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data
    restart: unless-stopped

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
      - ./ssl:/etc/nginx/ssl
    depends_on:
      - krishi-sakhi-api
    restart: unless-stopped

volumes:
  postgres_data:
  redis_data:
'''

nginx_config = '''events {
    worker_connections 1024;
}

http {
    upstream krishi_sakhi_api {
        server krishi-sakhi-api:8000;
    }

    server {
        listen 80;
        server_name api.krishisakhi.com;

        # Redirect HTTP to HTTPS
        return 301 https://$server_name$request_uri;
    }

    server {
        listen 443 ssl http2;
        server_name api.krishisakhi.com;

        ssl_certificate /etc/nginx/ssl/cert.pem;
        ssl_certificate_key /etc/nginx/ssl/key.pem;

        # API endpoints
        location / {
            proxy_pass http://krishi_sakhi_api;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
            
            # Timeouts for ML processing
            proxy_connect_timeout 60s;
            proxy_send_timeout 60s;
            proxy_read_timeout 60s;
        }

        # Health check endpoint
        location /health {
            proxy_pass http://krishi_sakhi_api/;
            access_log off;
        }

        # Rate limiting
        limit_req_zone $binary_remote_addr zone=api:10m rate=10r/s;
        limit_req zone=api burst=20 nodelay;
    }
}
'''

# Save all configuration files
configs = {
    'Dockerfile': docker_file,
    'requirements.txt': requirements,
    'docker-compose.yml': docker_compose,
    'nginx.conf': nginx_config
}

for filename, content in configs.items():
    with open(filename, 'w') as f:
        f.write(content)
    print(f"✅ Created {filename}")

# Create deployment script
deploy_script = '''#!/bin/bash

# Krishi Sakhi API Deployment Script

echo "🚀 Deploying Krishi Sakhi AI/ML API..."

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    exit 1
fi

# Check if Docker Compose is installed
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi

# Create necessary directories
mkdir -p models logs ssl

echo "📦 Building Docker images..."
docker-compose build

echo "🔧 Training ML models..."
python train_models.py

echo "🚀 Starting services..."
docker-compose up -d

echo "⏳ Waiting for services to start..."
sleep 30

echo "🏥 Checking service health..."
curl -f http://localhost:8000/ || {
    echo "❌ API health check failed"
    docker-compose logs krishi-sakhi-api
    exit 1
}

echo "✅ Deployment successful!"
echo "📚 API Documentation: http://localhost:8000/docs"
echo "🔍 Health Check: http://localhost:8000/"
echo "📊 Service Status:"
docker-compose ps

echo "🎯 Next steps:"
echo "1. Configure SSL certificates in ./ssl/"
echo "2. Update environment variables in docker-compose.yml"
echo "3. Set up proper database credentials"
echo "4. Configure domain name in nginx.conf"
echo "5. Set up monitoring and logging"
'''

with open('deploy.sh', 'w') as f:
    f.write(deploy_script)

# Make deploy script executable
import os
os.chmod('deploy.sh', 0o755)

print("✅ Created deploy.sh (deployment script)")
print("\n🐳 Docker deployment files created:")
print("- Dockerfile")
print("- docker-compose.yml") 
print("- nginx.conf")
print("- requirements.txt")
print("- deploy.sh")

print("\n🚀 To deploy:")
print("1. chmod +x deploy.sh")
print("2. ./deploy.sh")
print("3. Access API at http://localhost:8000/docs")