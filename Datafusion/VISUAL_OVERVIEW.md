# 📊 B2B Data Fusion Engine - Visual Overview

## System Architecture

```
┌────────────────────────────────────────────────────────────────┐
│                    FRONTEND (React + Vite)                     │
│                        Port: 3000                              │
│                                                                │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │  UploadForm          SummaryCard         GraphView       │ │
│  │  - File Input        - Card Display      - D3 Graph      │ │
│  │  - Load Demo         - Confidence        - Interactions  │ │
│  │  - Submit            - Justifications    - Visualization │ │
│  └──────────────────────────────────────────────────────────┘ │
│                          ▲                                     │
│                          │                                     │
│                     api.js (Axios)                             │
│                          │                                     │
└──────────────────────────┼─────────────────────────────────────┘
                           │
                    HTTP/REST Requests
                           │
                    JSON Responses
                           │
┌──────────────────────────▼─────────────────────────────────────┐
│              BACKEND (FastAPI + Python)                        │
│                        Port: 8000                              │
│                                                                │
│  ┌───────────────────────────────────────────────────────┐   │
│  │                  FastAPI Routes                       │   │
│  │  POST /upload  │  GET /graph  │  GET /demo           │   │
│  │  GET /profile  │  GET /       │                      │   │
│  └───────────────────────────────────────────────────────┘   │
│         │                 │              │                   │
│         ▼                 ▼              ▼                   │
│  ┌─────────────┐ ┌──────────────┐ ┌─────────────┐          │
│  │  Upload     │ │  Graph Data  │ │   Demo      │          │
│  │  Handler    │ │  Retrieval   │ │  Generator  │          │
│  └─────────────┘ └──────────────┘ └─────────────┘          │
│         │                                                    │
│         ▼                                                    │
│  ┌─────────────────────────────────────────────────────┐   │
│  │           Extractors Module                         │   │
│  │                                                     │   │
│  │  ┌──────────────┐  ┌──────────────┐              │   │
│  │  │ HTML Parser  │  │ PDF Parser   │              │   │
│  │  │              │  │              │              │   │
│  │  │ BeautifulSoup│  │ pdfplumber   │              │   │
│  │  └──────────────┘  └──────────────┘              │   │
│  │                                                     │   │
│  │  ┌──────────────┐  ┌──────────────┐              │   │
│  │  │ Entity       │  │ Graph        │              │   │
│  │  │ Extractor    │  │ Builder      │              │   │
│  │  │              │  │              │              │   │
│  │  │ 6 fields     │  │ NetworkX     │              │   │
│  │  └──────────────┘  └──────────────┘              │   │
│  └─────────────────────────────────────────────────────┘   │
│         │                                                    │
│         ▼                                                    │
│  ┌─────────────────────────────────────────────────────┐   │
│  │         JSON Response (Profile + Graph)            │   │
│  │                                                     │   │
│  │  {                                                  │   │
│  │    "company_name": "...",                          │   │
│  │    "profile": {                                    │   │
│  │      "business_summary": {...},                   │   │
│  │      "products": {...},                           │   │
│  │      "industries": {...},                         │   │
│  │      ...                                           │   │
│  │    },                                              │   │
│  │    "graph": {                                      │   │
│  │      "nodes": [...],                              │   │
│  │      "edges": [...]                               │   │
│  │    }                                               │   │
│  │  }                                                  │   │
│  └─────────────────────────────────────────────────────┘   │
│                                                                │
└────────────────────────────────────────────────────────────────┘
```

## Data Flow Diagram

```
User Action → File Upload
     │
     ▼
HTML & PDF Files
     │
     ├─────────────────────┬─────────────────────┐
     ▼                     ▼                     ▼
HTML Parser          PDF Parser            (Optional)
  │                    │
  ├─ Extract text     ├─ Extract text
  ├─ Parse sections   ├─ Extract pages
  ├─ Get title        └─ Extract tables
  └─ Get metadata
     │                    │
     └────────────────────┴─────────────────┐
                                            ▼
                      Combined Text Sources
                            │
                            ▼
                  Entity Extraction
                            │
        ┌───────────────────┼───────────────────┐
        │                   │                   │
        ▼                   ▼                   ▼
  Business Summary    Products          Industries
        │                   │                   │
        ├─ First 3 para    ├─ Keywords        ├─ Mapping
        ├─ Meta tag        ├─ Matching        └─ Scoring
        └─ Scoring         └─ Scoring
        
  Regions           Hiring Focus        Recent Events
        │                   │                   │
        ├─ Keywords        ├─ Keywords        ├─ Patterns
        ├─ Mapping         ├─ Section search  ├─ Date + verb
        └─ Scoring         └─ Scoring         └─ Scoring

        │                   │                   │
        └───────────────────┼───────────────────┘
                            ▼
                  Unified Profile
            (6 fields + Confidence)
                            │
                            ├─ Prepare JSON
                            │
                            ▼
                      Graph Building
                            │
        ┌───────────────────┼───────────────────┐
        │                   │                   │
        ▼                   ▼                   ▼
    Create Nodes       Build Edges         Apply Styling
        │                   │                   │
        ├─ Company         ├─ OFFERS          ├─ Colors
        ├─ Products        ├─ SERVES          ├─ Sizes
        ├─ Industries      ├─ OPERATES_IN     └─ Types
        ├─ Regions         ├─ HIRING_FOR
        ├─ Hiring          ├─ INCLUDES
        └─ Events          └─ HAD_EVENT
        
        │                   │                   │
        └───────────────────┼───────────────────┘
                            ▼
                      Graph Structure
            (Nodes + Edges + Metadata)
                            │
                            ├─ Convert to JSON
                            │
                            ▼
                    API Response
        (Profile + Graph + Metadata)
                            │
                            ├─ Send to Frontend
                            │
                            ▼
                      Frontend Rendering
                            │
        ┌───────────────────┼───────────────────┐
        │                   │                   │
        ▼                   ▼                   ▼
    Summary Cards      Graph Viz             Metadata
        │                   │                   │
        ├─ 6 cards         ├─ D3 sim          ├─ Sources
        ├─ Values          ├─ Nodes           ├─ Time
        ├─ Confidence      ├─ Edges           └─ Count
        └─ Justification   └─ Interact
        
        │                   │                   │
        └───────────────────┼───────────────────┘
                            ▼
                      Display Complete Profile
```

## Component Hierarchy

```
App (Root)
├── Header
│   └── Title + Description
│
├── Main Content
│   ├── UploadForm
│   │   ├── FileInput (HTML)
│   │   ├── FileInput (PDF)
│   │   ├── ErrorMessage
│   │   ├── Buttons
│   │   │   ├── Analyze
│   │   │   └── Load Demo
│   │   └── Info
│   │
│   └── Results (Conditional)
│       ├── CompanyHeader
│       │   ├── Title
│       │   └── Metadata
│       │
│       ├── SummarySection
│       │   └── SummaryCard (x6)
│       │       ├── Title
│       │       ├── Value
│       │       ├── Confidence Badge
│       │       └── Justification
│       │
│       └── GraphSection
│           └── GraphView
│               ├── SVG Canvas
│               └── Legend
│
└── Footer
```

## Extraction Engine

```
Input Text
    │
    ▼
Business Summary Extractor
    ├─ Split by sentences
    ├─ Check meta tags
    ├─ Get first N sentences
    └─ Confidence: 0.3-0.9
    
Industries Extractor
    ├─ Industry keywords map
    │   ├─ Technology: [software, saas, cloud, ai, ...]
    │   ├─ Healthcare: [healthcare, medical, pharma, ...]
    │   ├─ Finance: [banking, finance, fintech, ...]
    │   └─ ... (8 industries)
    ├─ Count keyword matches
    ├─ Score by frequency
    └─ Confidence: 0.3-0.9

Products Extractor
    ├─ Keywords: product, solution, service
    ├─ Regex patterns
    ├─ Extract items
    └─ Confidence: 0.6-0.8

Regions Extractor
    ├─ Region keywords map
    │   ├─ North America: [usa, us, canada, ...]
    │   ├─ Europe: [europe, uk, germany, ...]
    │   └─ ... (4 regions)
    ├─ Count mentions
    └─ Confidence: 0.5-0.85

Hiring Extractor
    ├─ Find "careers" section
    ├─ Keywords: engineer, developer, designer, ...
    ├─ Extract roles
    └─ Confidence: 0.6-0.8

Events Extractor
    ├─ Pattern: date + verb
    ├─ Verbs: launched, raised, partnered, ...
    ├─ Extract events
    └─ Confidence: 0.4-0.7

All Extractors
    ├─ Merge results
    ├─ Deduplicate
    ├─ Calculate confidence
    └─ Generate justifications
```

## Graph Structure Example

```
Company Node (Center)
    │
    ├─ OFFERS ──► Product Nodes (Orange)
    │   ├─ AI Platform
    │   ├─ Analytics Engine
    │   └─ Cloud Infrastructure
    │
    ├─ SERVES ──► Industry Nodes (Green)
    │   ├─ Technology
    │   ├─ Healthcare
    │   └─ Finance
    │
    ├─ OPERATES_IN ──► Region Nodes (Red)
    │   ├─ USA
    │   ├─ Europe
    │   └─ Asia-Pacific
    │
    ├─ HIRING_FOR ──► Hiring Node (Purple)
    │   │
    │   └─ INCLUDES ──► Role Nodes (Yellow)
    │       ├─ Engineers
    │       ├─ Data Scientists
    │       └─ Managers
    │
    └─ HAD_EVENT ──► Event Nodes (Cyan)
        ├─ Raised $50M
        ├─ Launched v3.0
        └─ Expanded to APAC
```

## File Structure Tree

```
Datafusion/
│
├── 📄 Documentation
│   ├── README.md (5 KB)
│   ├── SETUP.md (8 KB)
│   ├── QUICK_START.md (6 KB)
│   ├── ARCHITECTURE.md (10 KB)
│   ├── DEPLOYMENT.md (10 KB)
│   ├── INDEX.md (8 KB)
│   └── PROJECT_COMPLETE.txt (5 KB)
│
├── 🖥️ Backend (Python)
│   ├── main.py (2 KB)
│   ├── requirements.txt (0.2 KB)
│   ├── test_extraction.py (1 KB)
│   ├── .env.example (0.3 KB)
│   └── extractors/ (4 KB total)
│       ├── __init__.py
│       ├── html_parser.py (2 KB)
│       ├── pdf_parser.py (1.5 KB)
│       ├── entity_extractor.py (6 KB)
│       └── graph_builder.py (4 KB)
│
├── 🎨 Frontend (React)
│   ├── package.json (1 KB)
│   ├── vite.config.js (0.5 KB)
│   ├── index.html (0.3 KB)
│   ├── .env.example (0.2 KB)
│   └── src/ (8 KB total)
│       ├── main.jsx (0.2 KB)
│       ├── App.jsx (3 KB)
│       ├── api.js (1.5 KB)
│       ├── App.css (4 KB)
│       ├── components/
│       │   ├── UploadForm.jsx (2 KB)
│       │   ├── SummaryCard.jsx (1.5 KB)
│       │   └── GraphView.jsx (3 KB)
│       └── styles/
│           ├── UploadForm.css (3 KB)
│           ├── SummaryCard.css (3 KB)
│           └── GraphView.css (2 KB)
│
└── 🔧 Configuration
    ├── START.bat (0.5 KB)
    ├── start.sh (0.8 KB)
    └── .gitignore (1 KB)

Total: ~50 KB documentation + 30 KB code = 80 KB
```

---

**All systems visual and ready for deployment! 🚀**
