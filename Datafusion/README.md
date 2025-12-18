# 🔄 B2B Data Fusion Engine - Hackathon MVP

A complete multi-source company intelligence extraction and visualization platform built with FastAPI + React.

## 🎯 Features

- **Multi-Source Data Fusion**: Merge HTML and PDF documents into unified company profiles
- **Intelligent Entity Extraction**: Extract business summary, products, industries, regions, hiring focus, and recent events
- **Confidence Scoring**: Each extracted field includes a 0-1 confidence score with justification
- **Interactive Graph Visualization**: D3-based visualization of extracted entities and relationships
- **Demo-Friendly**: Pre-loaded sample data for immediate testing
- **Offline-Ready**: No external APIs required, runs completely offline

## 🏗️ Tech Stack

### Backend
- **Framework**: FastAPI
- **HTML Parsing**: BeautifulSoup
- **PDF Parsing**: pdfplumber
- **Graph Data**: NetworkX
- **Async Support**: Uvicorn

### Frontend
- **Framework**: React + Vite
- **Visualization**: D3.js
- **HTTP Client**: Axios
- **Styling**: CSS3

## 📁 Project Structure

```
Datafusion/
├── backend/
│   ├── main.py                 # FastAPI application
│   ├── requirements.txt        # Python dependencies
│   └── extractors/
│       ├── __init__.py
│       ├── html_parser.py      # HTML extraction logic
│       ├── pdf_parser.py       # PDF extraction logic
│       ├── entity_extractor.py # Entity extraction rules
│       └── graph_builder.py    # Graph construction
│
└── frontend/
    ├── package.json            # Node dependencies
    ├── vite.config.js         # Vite configuration
    ├── index.html             # HTML entry point
    └── src/
        ├── main.jsx           # React entry point
        ├── App.jsx            # Main component
        ├── api.js             # API client
        ├── App.css            # Global styles
        ├── components/
        │   ├── UploadForm.jsx    # File upload interface
        │   ├── SummaryCard.jsx   # Profile card display
        │   └── GraphView.jsx     # Graph visualization
        └── styles/
            ├── UploadForm.css
            ├── SummaryCard.css
            └── GraphView.css
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 16+
- npm or yarn

### Backend Setup

```bash
cd backend
pip install -r requirements.txt
python main.py
```

The backend will start on `http://localhost:8000`

**API Endpoints:**
- `GET /` - Health check
- `POST /upload` - Upload HTML + PDF files
- `GET /graph` - Retrieve graph structure
- `GET /profile` - Get current profile
- `GET /demo` - Load demo data

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

The frontend will start on `http://localhost:3000`

## 📋 Usage

### Option 1: Upload Your Files

1. Open http://localhost:3000 in your browser
2. Upload an HTML file (company website dump)
3. Upload a PDF file (product brochure)
4. Click "Analyze"
5. View the unified profile and graph visualization

### Option 2: Load Demo Data

1. Click "Load Demo" button
2. See sample TechVision Solutions data
3. Explore the extracted profile and graph

## 🔍 Data Extraction

The engine extracts:

| Field | Source Strategy | Confidence |
|-------|-----------------|-----------|
| **Business Summary** | First paragraphs + meta description | 0.8-0.9 |
| **Products** | Keywords: "product", "solution", "service" | 0.6-0.8 |
| **Industries** | Industry keyword mapping | 0.5-0.9 |
| **Regions** | Country/city mention detection | 0.5-0.9 |
| **Hiring Focus** | Keywords: "hiring", "careers", "roles" | 0.5-0.8 |
| **Recent Events** | Date + action verb patterns | 0.4-0.7 |

## 📊 Example Output

```json
{
  "company_name": "TechVision Solutions",
  "profile": {
    "business_summary": {
      "value": "Leading AI and machine learning solutions provider...",
      "confidence": 0.85,
      "justification": "Mentioned in website and brochure"
    },
    "products": {
      "value": ["AI Platform", "Analytics Engine", "Cloud Infrastructure"],
      "confidence": 0.75,
      "justification": "Found 3 product mentions in documents"
    },
    ...
  },
  "graph": {
    "nodes": [...],
    "edges": [...]
  }
}
```

## 🎨 Graph Visualization

The graph shows:
- **Blue Node**: Central company entity
- **Orange Nodes**: Products offered
- **Green Nodes**: Target industries
- **Red Nodes**: Geographic regions
- **Purple Nodes**: Hiring focus areas
- **Cyan Nodes**: Recent events

Arrows indicate relationships (e.g., OFFERS, SERVES, OPERATES_IN)

## 🧪 Demo Walkthrough (< 5 seconds)

1. Click "Load Demo"
2. See TechVision Solutions profile load
3. View 6 summary cards with confidence scores
4. Explore interactive graph visualization
5. Click and drag nodes to explore relationships

## 🔧 Configuration

### Backend Configuration

Edit `main.py` to:
- Change API port (default 8000)
- Modify extraction rules in `extractors/entity_extractor.py`
- Adjust confidence thresholds
- Add new entity types

### Frontend Configuration

Edit `vite.config.js` to:
- Change dev server port (default 3000)
- Modify backend API URL
- Adjust build settings

## 📈 Performance

- **File Processing**: < 2 seconds for typical HTML + PDF
- **Graph Generation**: < 1 second
- **Full Pipeline**: < 5 seconds end-to-end

## 🛠️ Development

### Adding New Entity Types

1. Add extraction logic to `entity_extractor.py`
2. Add graph nodes in `graph_builder.py`
3. Add display card in frontend

### Customizing Extraction Rules

Edit keyword mappings in `entity_extractor.py`:
```python
self.industry_keywords = {
    'Your Industry': ['keyword1', 'keyword2', ...],
    ...
}
```

## 📝 API Examples

### Upload Files
```bash
curl -X POST -F "html_file=@company.html" \
     -F "pdf_file=@brochure.pdf" \
     http://localhost:8000/upload
```

### Get Graph
```bash
curl http://localhost:8000/graph
```

### Load Demo
```bash
curl http://localhost:8000/demo
```

## ✨ Key Features

✅ **Zero Training**: Rule-based extraction, no ML models
✅ **Offline Ready**: No external APIs or internet required
✅ **Fast Processing**: Completes in < 5 seconds
✅ **Explainable**: Every field has justification
✅ **Interactive**: D3-based graph visualization
✅ **Production Ready**: Clean code, error handling, CORS enabled

## 🚧 Future Enhancements

- Support for additional formats (Word, Excel)
- LLM integration for improved extraction accuracy
- Full-text search capabilities
- Data export (JSON, CSV, PDF)
- Multi-company comparison
- Historical data tracking
- Advanced visualization filters

## 📄 License

MIT License - Build with ❤️ for Hackathon

## 🎯 Next Steps

1. Start backend: `cd backend && python main.py`
2. Start frontend: `cd frontend && npm run dev`
3. Open http://localhost:3000
4. Click "Load Demo" to see it in action!

---

**Built for Speed**: Complete MVP in < 2 hours ⚡

