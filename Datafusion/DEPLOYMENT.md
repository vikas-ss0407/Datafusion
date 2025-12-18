# 🎯 Deployment & Production Guide

Complete guide for deploying the B2B Data Fusion Engine to production.

---

## 📋 Pre-Deployment Checklist

- [ ] All tests passing
- [ ] No console errors in browser
- [ ] No Python warnings
- [ ] Environment variables configured
- [ ] CORS settings updated for production
- [ ] File upload limits verified
- [ ] Rate limiting configured
- [ ] Logging enabled
- [ ] Error tracking setup
- [ ] Backup strategy defined

---

## 🚀 Quick Deployment Options

### Option 1: Heroku (Fastest - 5 minutes)

#### Backend
```bash
# Install Heroku CLI
# https://devcenter.heroku.com/articles/heroku-cli

# Create app
heroku create your-app-name

# Add buildpacks
heroku buildpacks:add heroku/python
heroku buildpacks:add heroku/nodejs

# Create Procfile
echo "web: gunicorn -w 4 -b 0.0.0.0:\$PORT main:app" > Procfile

# Deploy
git push heroku main

# Check logs
heroku logs --tail
```

#### Frontend
```bash
# Option 1: Deploy separately to Netlify
npm run build
# Drag dist/ folder to Netlify

# Option 2: Serve from Heroku
# Add in main.py:
from fastapi.staticfiles import StaticFiles
app.mount("/", StaticFiles(directory="frontend/dist", html=True))
```

### Option 2: Docker + AWS/Azure/GCP (10 minutes)

#### Create Dockerfiles

**backend/Dockerfile**
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

**frontend/Dockerfile**
```dockerfile
FROM node:18-alpine as builder

WORKDIR /app

COPY package*.json ./
RUN npm ci

COPY . .
RUN npm run build

FROM nginx:alpine
COPY --from=builder /app/dist /usr/share/nginx/html
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

#### Build & Push to Registry
```bash
# Login to registry (AWS ECR, Azure ACR, GCP)
docker login

# Build and tag
docker build -t your-registry/data-fusion-backend:latest backend/
docker build -t your-registry/data-fusion-frontend:latest frontend/

# Push
docker push your-registry/data-fusion-backend:latest
docker push your-registry/data-fusion-frontend:latest
```

#### Deploy to Services

**AWS (ECS + ALB)**
```bash
# Create task definitions and services via AWS Console
# Or use CloudFormation/Terraform
```

**Azure (Container Instances + App Service)**
```bash
az container create \
  --resource-group myResourceGroup \
  --name data-fusion-backend \
  --image myregistry.azurecr.io/data-fusion-backend:latest \
  --ports 8000 \
  --environment-variables API_PORT=8000
```

**GCP (Cloud Run)**
```bash
gcloud run deploy data-fusion-backend \
  --image gcr.io/my-project/data-fusion-backend:latest \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated
```

### Option 3: Traditional VM Deployment (15 minutes)

```bash
# SSH into server
ssh user@your-server.com

# Install dependencies
sudo apt-get update
sudo apt-get install -y python3.11 python3-pip nodejs npm nginx

# Clone repo
cd /var/www
git clone https://github.com/yourusername/data-fusion.git
cd data-fusion

# Setup backend
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Setup frontend
cd ../frontend
npm install
npm run build

# Configure Nginx (reverse proxy)
sudo cp nginx.conf /etc/nginx/sites-available/data-fusion
sudo ln -s /etc/nginx/sites-available/data-fusion /etc/nginx/sites-enabled/
sudo systemctl restart nginx

# Run backend with supervisor
sudo cp backend.conf /etc/supervisor/conf.d/
sudo supervisorctl reread
sudo supervisorctl update
```

---

## 🔧 Production Configuration

### Backend (main.py Updates)

```python
import os
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.middleware.gzip import GZIPMiddleware
from slowapi import Limiter
from slowapi.util import get_remote_address

# Load environment variables
API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", 8000))
CORS_ORIGINS = os.getenv("CORS_ORIGINS", "*").split(",")
MAX_FILE_SIZE = int(os.getenv("MAX_FILE_SIZE", 10485760))
ENV = os.getenv("ENV", "development")

# Initialize app
app = FastAPI(
    title="B2B Data Fusion Engine",
    version="1.0.0",
    docs_url="/docs" if ENV == "development" else None,
    redoc_url="/redoc" if ENV == "development" else None,
)

# Security middleware
app.add_middleware(TrustedHostMiddleware, allowed_hosts=["yourdomain.com"])

# Compression
app.add_middleware(GZIPMiddleware, minimum_size=1000)

# Rate limiting
limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter

# CORS (restricted)
if ENV == "production":
    allowed_origins = [
        "https://yourdomain.com",
        "https://www.yourdomain.com"
    ]
else:
    allowed_origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)

# Rate limiting on endpoints
@app.post("/upload")
@limiter.limit("10/minute")
async def upload_files(request: Request, ...):
    # implementation
    pass
```

### Frontend (.env.production)

```
VITE_API_URL=https://api.yourdomain.com
VITE_DEBUG=false
VITE_ANALYTICS=true
```

### Environment Variables

**backend/.env**
```
API_HOST=0.0.0.0
API_PORT=8000
ENV=production
CORS_ORIGINS=https://yourdomain.com,https://www.yourdomain.com
MAX_FILE_SIZE=10485760
LOG_LEVEL=INFO
DEBUG=False
```

---

## 🔐 Security Hardening

### API Security
```python
# 1. Add authentication (optional)
from fastapi.security import HTTPBearer
security = HTTPBearer()

# 2. Add rate limiting
from slowapi import Limiter

# 3. Validate file uploads
def validate_upload(file: UploadFile):
    if not file.filename.endswith(('.html', '.pdf')):
        raise HTTPException(400, "Invalid file type")
    if file.size > MAX_FILE_SIZE:
        raise HTTPException(413, "File too large")

# 4. Sanitize file names
from werkzeug.utils import secure_filename
filename = secure_filename(file.filename)

# 5. Add HTTPS redirect
from fastapi.middleware.httpsredirect import HTTPSRedirectMiddleware
if ENV == "production":
    app.add_middleware(HTTPSRedirectMiddleware)
```

### Frontend Security
```javascript
// 1. Content Security Policy headers (via nginx)
// 2. No sensitive data in localStorage
// 3. HTTPS everywhere
// 4. Validate file before upload
// 5. Sanitize user input
```

### Nginx Configuration
```nginx
# /etc/nginx/sites-available/data-fusion

upstream backend {
    server 127.0.0.1:8000;
}

upstream frontend {
    server 127.0.0.1:3000;
}

server {
    listen 443 ssl http2;
    server_name yourdomain.com www.yourdomain.com;

    ssl_certificate /etc/letsencrypt/live/yourdomain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/yourdomain.com/privkey.pem;

    # Security headers
    add_header Strict-Transport-Security "max-age=31536000" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-XSS-Protection "1; mode=block" always;

    # Backend API
    location /api/ {
        proxy_pass http://backend;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # Frontend
    location / {
        proxy_pass http://frontend;
        proxy_set_header Host $host;
        proxy_buffering off;
    }
}

# Redirect HTTP to HTTPS
server {
    listen 80;
    server_name yourdomain.com www.yourdomain.com;
    return 301 https://$server_name$request_uri;
}
```

---

## 📊 Monitoring & Logging

### Application Monitoring

```python
# Add to main.py
import logging
from pythonjsonlogger import jsonlogger

# Setup JSON logging
logger = logging.getLogger()
logHandler = logging.StreamHandler()
formatter = jsonlogger.JsonFormatter()
logHandler.setFormatter(formatter)
logger.addHandler(logHandler)
logger.setLevel(logging.INFO)

# Log events
logger.info("API request", extra={"path": request.url, "method": request.method})
```

### Error Tracking (Sentry)

```python
import sentry_sdk
from sentry_sdk.integrations.fastapi import FastApiIntegration

sentry_sdk.init(
    dsn="https://your-sentry-key@sentry.io/project-id",
    integrations=[FastApiIntegration()],
    traces_sample_rate=0.1,
    environment="production"
)
```

### Performance Monitoring

```python
# Add middleware to track response times
from time import time

@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start_time = time()
    response = await call_next(request)
    process_time = time() - start_time
    response.headers["X-Process-Time"] = str(process_time)
    logger.info("Request completed", extra={
        "path": request.url.path,
        "method": request.method,
        "duration_ms": process_time * 1000
    })
    return response
```

---

## 🔄 CI/CD Pipeline

### GitHub Actions Example

```yaml
# .github/workflows/deploy.yml
name: Deploy

on:
  push:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.11'
      
      - name: Install dependencies
        run: |
          cd backend
          pip install -r requirements.txt
      
      - name: Run tests
        run: |
          cd backend
          python -m pytest

  deploy:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      
      - name: Deploy to production
        run: |
          # Deploy script
          ./deploy.sh
        env:
          DEPLOY_KEY: ${{ secrets.DEPLOY_KEY }}
```

---

## 📈 Scaling Strategies

### Horizontal Scaling
```
Load Balancer
    ↓
┌───┬───┬───┐
│ API 1 │ API 2 │ API 3 │
└───┴───┴───┘
    ↓
PostgreSQL Cluster
```

### Caching Strategy
```python
# Add Redis caching
from redis import Redis
redis_client = Redis(host='localhost', port=6379)

@app.get("/graph")
async def get_graph():
    # Check cache first
    cached = redis_client.get("graph_data")
    if cached:
        return json.loads(cached)
    
    # Fetch from storage
    data = get_graph_data()
    
    # Cache for 1 hour
    redis_client.setex("graph_data", 3600, json.dumps(data))
    
    return data
```

### Database Integration
```python
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "postgresql://user:password@host/dbname"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Store profiles
def save_profile(company_name: str, profile: dict):
    db = SessionLocal()
    db.create(CompanyProfile(name=company_name, data=profile))
    db.commit()
```

---

## 🧪 Production Testing

### Load Testing

```bash
# Install Apache Bench
apt-get install apache2-utils

# Test 1000 requests with 10 concurrent
ab -n 1000 -c 10 https://yourdomain.com/

# Or use wrk
wrk -t4 -c100 -d30s https://yourdomain.com/
```

### Uptime Monitoring

```bash
# Use services like:
# - Uptime Robot (free)
# - PagerDuty
# - Datadog
# - New Relic
```

---

## 📊 Post-Deployment Checklist

- [ ] API responding on production URL
- [ ] Frontend loads without errors
- [ ] File upload works
- [ ] Demo endpoint works
- [ ] Graph renders
- [ ] HTTPS enabled
- [ ] SSL certificate valid
- [ ] Logs being captured
- [ ] Error tracking working
- [ ] Performance acceptable
- [ ] No 404/500 errors
- [ ] Analytics tracking
- [ ] Backups configured
- [ ] Monitoring alerts active

---

## 🔄 Rolling Back

### If Something Goes Wrong

```bash
# Git rollback
git revert <commit-hash>
git push production main

# Docker rollback
docker service update --image myregistry/app:previous data-fusion-backend

# Heroku rollback
heroku releases:rollback v42
```

---

## 📞 Support & Troubleshooting

### Production Issues

**Issue: High API latency**
- Solution: Enable caching, check database, add more replicas

**Issue: File uploads failing**
- Solution: Check disk space, increase upload limit, verify permissions

**Issue: Graph rendering slow**
- Solution: Reduce node count, optimize D3.js, use pagination

**Issue: Memory leak**
- Solution: Profile with memory_profiler, check for unclosed connections

---

## 🎯 Maintenance

### Regular Tasks
- Monitor logs daily
- Check error tracking weekly
- Performance review weekly
- Security updates monthly
- Database backups daily
- SSL certificate renewal (90 days before expiry)

### Backup Strategy
```bash
# Database backup
pg_dump production > backup-$(date +%Y%m%d).sql

# Store in S3/Azure Blob
aws s3 cp backup-*.sql s3://backups/db/

# Retention: Keep 30 days
```

---

**Your B2B Data Fusion Engine is now production-ready! 🚀**
