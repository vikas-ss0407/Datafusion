# 🚀 Setup & Deployment Guide

Complete setup instructions for the B2B Data Fusion Engine MVP.

## ⚡ Quick Start (5 minutes)

### Windows
```bash
# Terminal 1 - Backend
cd backend
pip install -r requirements.txt
python main.py

# Terminal 2 - Frontend  
cd frontend
npm install
npm run dev
```

Then open: http://localhost:3000

### Mac/Linux
```bash
# Or simply run:
chmod +x start.sh
./start.sh
```

---

## 📋 Prerequisites

### System Requirements
- **OS**: Windows 10+, macOS 10.14+, Ubuntu 18.04+
- **RAM**: 2GB minimum
- **Disk Space**: 500MB

### Software
- **Python**: 3.8 or higher ([download](https://www.python.org/downloads/))
- **Node.js**: 16.x or higher ([download](https://nodejs.org/))
- **npm**: 8.x or higher (included with Node.js)

### Verify Installation
```bash
# Check Python
python --version    # Should be 3.8+

# Check Node.js
node --version      # Should be 16.x+
npm --version       # Should be 8.x+
```

---

## 🔧 Backend Setup

### Step 1: Install Dependencies
```bash
cd Datafusion/backend
pip install -r requirements.txt
```

**Expected output:**
```
Requirement already satisfied: fastapi==0.104.1
Requirement already satisfied: uvicorn==0.24.0
Requirement already satisfied: pdfplumber==0.10.3
...
```

### Step 2: Verify Installation
```bash
python -c "from extractors import html_parser; print('✅ Backend ready!')"
```

### Step 3: Start Backend Server
```bash
python main.py
```

**Expected output:**
```
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### Testing Backend

**Health Check:**
```bash
curl http://localhost:8000/
# Response: {"status":"running","message":"B2B Data Fusion Engine API"}
```

**Load Demo:**
```bash
curl http://localhost:8000/demo
# Returns full demo profile + graph
```

---

## 🎨 Frontend Setup

### Step 1: Install Dependencies
```bash
cd Datafusion/frontend
npm install
```

**Expected output:**
```
up to date, audited X packages in Xs
```

### Step 2: Start Development Server
```bash
npm run dev
```

**Expected output:**
```
VITE v5.0.0 ready in XXX ms

➜  Local:   http://localhost:3000/
```

### Step 3: Open in Browser
Navigate to: http://localhost:3000

---

## 🧪 Testing

### Test 1: Demo Data (No Files)
1. Open http://localhost:3000
2. Click "Load Demo"
3. ✅ Should see TechVision Solutions profile

### Test 2: Upload Files
1. Create test HTML file (company website)
2. Create test PDF file (brochure)
3. Upload both files
4. ✅ Should see fused profile

### Test 3: API Endpoints
```bash
# Test graph endpoint
curl http://localhost:8000/graph

# Test profile endpoint
curl http://localhost:8000/profile

# Test demo endpoint
curl http://localhost:8000/demo
```

---

## 📦 Docker Setup (Optional)

### Build Images
```bash
# Backend
docker build -f backend/Dockerfile -t data-fusion-backend .

# Frontend
docker build -f frontend/Dockerfile -t data-fusion-frontend .
```

### Run Containers
```bash
# Backend
docker run -p 8000:8000 data-fusion-backend

# Frontend
docker run -p 3000:3000 data-fusion-frontend
```

---

## 🔗 API Reference

### POST /upload
Upload HTML and PDF files for analysis.

**Request:**
```bash
curl -X POST \
  -F "html_file=@website.html" \
  -F "pdf_file=@brochure.pdf" \
  http://localhost:8000/upload
```

**Response:**
```json
{
  "success": true,
  "company_name": "Company Name",
  "profile": {
    "business_summary": {...},
    "products": {...},
    "industries": {...},
    "regions": {...},
    "hiring_focus": {...},
    "recent_events": {...}
  },
  "graph": {
    "nodes": [...],
    "edges": [...]
  },
  "sources_used": 2
}
```

### GET /demo
Load pre-loaded demo data.

**Request:**
```bash
curl http://localhost:8000/demo
```

**Response:** Same as `/upload`

### GET /graph
Retrieve current graph structure.

**Request:**
```bash
curl http://localhost:8000/graph
```

**Response:**
```json
{
  "nodes": [
    {"id": "company", "label": "Company", "type": "company", "color": "#1f77b4"},
    ...
  ],
  "edges": [
    {"source": "company", "target": "product_0", "type": "OFFERS"},
    ...
  ]
}
```

### GET /profile
Get current company profile.

**Request:**
```bash
curl http://localhost:8000/profile
```

---

## 🐛 Troubleshooting

### Backend Won't Start

**Error: `ModuleNotFoundError: No module named 'fastapi'`**
```bash
# Solution: Install dependencies
cd backend
pip install -r requirements.txt
```

**Error: `Port 8000 already in use`**
```bash
# Solution: Use different port or kill process
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Mac/Linux
lsof -i :8000
kill -9 <PID>
```

### Frontend Won't Start

**Error: `npm: command not found`**
```bash
# Solution: Install Node.js from https://nodejs.org/
# Then verify:
npm --version
```

**Error: `Port 3000 already in use`**
```bash
# Edit vite.config.js
server: {
  port: 3001  // Change port
}
```

### Files Not Uploading

**Check 1:** Backend running on http://localhost:8000
```bash
curl http://localhost:8000/
```

**Check 2:** CORS enabled (should be by default)

**Check 3:** File size < 10MB

### Graph Not Showing

**Check:** D3.js library loaded
```bash
# Open browser console (F12)
# Type: console.log(d3)
# Should show D3 object
```

---

## 📊 Performance Optimization

### For Large Files (>5MB)

**Backend:**
1. Increase extraction timeout in `main.py`
2. Implement streaming upload
3. Add background task processing

**Frontend:**
1. Add progress bar in `UploadForm.jsx`
2. Implement file chunking
3. Add cancel upload button

### Example: Adding Progress Bar
```jsx
const [progress, setProgress] = useState(0);

const config = {
  onUploadProgress: (progressEvent) => {
    const percent = (progressEvent.loaded / progressEvent.total) * 100;
    setProgress(percent);
  }
};

const response = await axios.post(url, formData, config);
```

---

## 🔐 Security Considerations

### Production Deployment

1. **Disable CORS for specific origins**
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://yourdomain.com"],
)
```

2. **Add file upload size limit**
```python
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB
```

3. **Sanitize file names**
```python
import secure_filename
filename = secure_filename(file.filename)
```

4. **Add rate limiting**
```bash
pip install slowapi
```

5. **Enable HTTPS**
```bash
# Use reverse proxy (nginx, Apache)
```

---

## 📈 Scaling Considerations

### Database Integration
```python
# Add SQLAlchemy for data persistence
pip install sqlalchemy
```

### Caching
```python
# Add Redis for caching results
pip install redis
```

### Task Queue
```python
# Add Celery for background tasks
pip install celery
```

---

## 📝 Environment Variables

Create `.env` files for configuration:

**backend/.env**
```
API_HOST=0.0.0.0
API_PORT=8000
CORS_ORIGINS=*
MAX_FILE_SIZE=10485760
```

**frontend/.env**
```
VITE_API_URL=http://localhost:8000
```

---

## 🎯 Development Workflow

### Making Code Changes

**Backend Changes:**
1. Edit file in `backend/extractors/`
2. Save file
3. Restart backend: `python main.py`
4. Test via API: `curl http://localhost:8000/api-endpoint`

**Frontend Changes:**
1. Edit file in `frontend/src/`
2. Save file
3. Vite hot-reloads automatically
4. Refresh browser

### Running Tests
```bash
# Backend tests (create in backend/tests/)
pytest backend/tests/

# Frontend tests (if using Jest)
npm test
```

---

## 📦 Building for Production

### Backend
```bash
# Build Python package
python -m pip install build
python -m build

# Or containerize
docker build -t data-fusion-backend:prod backend/
```

### Frontend
```bash
cd frontend
npm run build

# Output in frontend/dist/
# Deploy to static hosting (Netlify, Vercel, AWS S3)
```

---

## 🚀 Deployment Options

### 1. Heroku
```bash
# Create Procfile
echo "web: gunicorn -w 4 -b 0.0.0.0:\$PORT main:app" > Procfile

# Deploy
heroku create
git push heroku main
```

### 2. AWS
```bash
# Backend: EC2 + RDS
# Frontend: S3 + CloudFront
# Use Terraform for IaC
```

### 3. Azure
```bash
# Backend: App Service
# Frontend: Static Web App
# Use Bicep for IaC
```

### 4. Google Cloud
```bash
# Backend: Cloud Run
# Frontend: Cloud Storage + CDN
# Use Deployment Manager
```

---

## 📞 Support

**Issues?**
1. Check README.md
2. Review error logs
3. Test endpoints with curl
4. Check browser console (F12)

**Debugging:**
```python
# Add logging to main.py
import logging
logging.basicConfig(level=logging.DEBUG)
```

---

**Ready to launch? Follow the Quick Start at the top! 🎉**
