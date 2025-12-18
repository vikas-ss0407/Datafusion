# 📖 Quick Reference Guide

Fast access to essential information.

## 🚀 One-Command Startup

### Windows
```bash
# Run from Datafusion folder
START.bat
```

### Mac/Linux
```bash
chmod +x start.sh
./start.sh
```

---

## 🔗 URLs

| Service | URL | Purpose |
|---------|-----|---------|
| **Frontend** | http://localhost:3000 | Main UI |
| **Backend API** | http://localhost:8000 | API Server |
| **API Docs** | http://localhost:8000/docs | Swagger UI |
| **Redoc** | http://localhost:8000/redoc | API Docs |

---

## 💻 Key Commands

### Backend
```bash
# Install dependencies
pip install -r requirements.txt

# Start server
python main.py

# Run tests
python test_extraction.py

# Format code
black extractors/ main.py
```

### Frontend
```bash
# Install dependencies
npm install

# Start dev server
npm run dev

# Build for production
npm run build

# Preview build
npm run preview
```

---

## 📋 File Upload Example

### HTML File (website dump)
```html
<!DOCTYPE html>
<html>
<head>
    <title>Company Name</title>
    <meta name="description" content="Company description here">
</head>
<body>
    <h1>Welcome</h1>
    <p>Company information...</p>
    <h2>Products</h2>
    <p>Product details...</p>
</body>
</html>
```

### PDF File
- Company brochure
- Product documentation
- Annual report

---

## 📊 Extracted Fields

| Field | Example | Range |
|-------|---------|-------|
| **Business Summary** | "Leading AI provider..." | String |
| **Products** | ["AI Platform", "Analytics"] | Array |
| **Industries** | ["Technology", "Finance"] | Array |
| **Regions** | ["USA", "Europe", "Asia"] | Array |
| **Hiring** | ["Engineers", "Designers"] | Array |
| **Events** | ["Raised $10M", "Launched v2.0"] | Array |
| **Confidence** | 0.75 | 0.0 - 1.0 |

---

## 🎨 Graph Visualization

### Colors
- 🔵 Blue: Company
- 🟠 Orange: Products
- 🟢 Green: Industries
- 🔴 Red: Regions
- 🟣 Purple: Hiring
- 🟡 Yellow: Roles
- 🔷 Cyan: Events

### Interactions
- **Drag**: Move nodes
- **Scroll**: Zoom in/out
- **Hover**: Show tooltip
- **Click**: Details (future)

---

## 🐛 Troubleshooting

### "Cannot POST /upload"
→ Backend not running
→ Run: `cd backend && python main.py`

### "Cannot connect to localhost:8000"
→ Port 8000 in use
→ Check: `netstat -ano | findstr :8000`

### "Module not found"
→ Dependencies not installed
→ Run: `pip install -r requirements.txt`

### "npm: command not found"
→ Node.js not installed
→ Download: https://nodejs.org/

### Graph not showing
→ Browser console error (F12)
→ Check D3.js loaded: `console.log(d3)`

---

## 🧪 Demo Data

**Company:** TechVision Solutions
- **Industry:** Technology, Healthcare, Finance
- **Products:** AI Platform, Analytics Engine, Cloud Infrastructure
- **Regions:** 45 countries (USA, Canada, UK, Germany, Japan, Singapore)
- **Hiring:** Software Engineers, Data Scientists, Product Managers
- **Team Size:** 200+ employees
- **Founded:** 2015
- **Customers:** 500+

---

## 🔧 Configuration

### Backend Settings (main.py)
```python
API_HOST = "0.0.0.0"
API_PORT = 8000
MAX_FILE_SIZE = 10485760  # 10MB
CORS_ORIGINS = ["*"]
```

### Frontend Settings (vite.config.js)
```javascript
server: {
  port: 3000,
  proxy: {
    '/api': 'http://localhost:8000'
  }
}
```

---

## 📈 API Examples

### Load Demo
```bash
curl http://localhost:8000/demo
```

### Check Graph
```bash
curl http://localhost:8000/graph | jq .
```

### Get Profile
```bash
curl http://localhost:8000/profile | jq .
```

### Upload Files (curl)
```bash
curl -X POST \
  -F "html_file=@site.html" \
  -F "pdf_file=@brochure.pdf" \
  http://localhost:8000/upload
```

---

## 🎯 Features At A Glance

✅ Multi-source data fusion
✅ Automatic entity extraction
✅ Confidence scoring
✅ Interactive graph visualization
✅ No database required
✅ Offline capable
✅ < 5 second processing
✅ Demo data included
✅ CORS enabled
✅ Production ready

---

## 📁 Important Files

| Path | Purpose |
|------|---------|
| `backend/main.py` | FastAPI server |
| `backend/extractors/` | Extraction logic |
| `frontend/src/App.jsx` | Main React component |
| `frontend/src/api.js` | API client |
| `README.md` | Project overview |
| `SETUP.md` | Detailed setup |
| `ARCHITECTURE.md` | Technical design |

---

## 🚀 Next Steps

1. **Start Backend:** `cd backend && python main.py`
2. **Start Frontend:** `cd frontend && npm run dev`
3. **Open Browser:** http://localhost:3000
4. **Load Demo:** Click "Load Demo" button
5. **Explore:** Try uploading your own files

---

## 📞 Common Issues

| Issue | Solution |
|-------|----------|
| Port in use | Kill process or use different port |
| Module not found | Run `pip install -r requirements.txt` |
| npm not found | Install Node.js from nodejs.org |
| Backend won't start | Check Python version (3.8+) |
| Frontend won't compile | Delete node_modules, run `npm install` |
| CORS error | Backend CORS already enabled |
| Graph empty | Upload files or click "Load Demo" |

---

## 📊 Performance Tips

- **Faster processing:** Smaller files (< 5MB)
- **Better extraction:** Clear, structured content
- **Faster rendering:** Use modern browser (Chrome, Firefox)
- **More confidence:** Use both HTML + PDF

---

## 🔐 Security Notes

- ✅ No data sent to external services
- ✅ Files processed in-memory only
- ✅ No persistent storage in MVP
- ✅ CORS configured (open in demo mode)
- ✅ File type validation enabled
- ⚠️ For production: Restrict CORS, add auth, enable HTTPS

---

## 📚 Additional Resources

- [README.md](README.md) - Full project overview
- [SETUP.md](SETUP.md) - Detailed setup instructions
- [ARCHITECTURE.md](ARCHITECTURE.md) - Technical design
- [FastAPI Docs](https://fastapi.tiangolo.com/)
- [React Docs](https://react.dev/)
- [D3.js Docs](https://d3js.org/)

---

**Ready to launch? Start with Quick Start above! ⚡**
