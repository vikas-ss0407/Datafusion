from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, List, Optional
import os

from extractors.html_parser import parse_html
from extractors.pdf_parser import parse_pdf
from extractors.entity_extractor import extract_entities
from extractors.graph_builder import build_graph

# Initialize FastAPI app
app = FastAPI(title="B2B Data Fusion Engine", version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Store graph data in memory
graph_data = {
    'nodes': [],
    'edges': []
}

profile_data = {}

class CompanyProfile(BaseModel):
    business_summary: Dict
    products: Dict
    industries: Dict
    regions: Dict
    hiring_focus: Dict
    recent_events: Dict

def get_mock_html() -> str:
    """Return mock HTML content for demo"""
    return """
    <html>
    <head>
        <title>TechVision Solutions Inc.</title>
        <meta name="description" content="Leading AI and machine learning solutions provider for enterprise customers">
    </head>
    <body>
        <h1>TechVision Solutions - Enterprise AI Platform</h1>
        <p>TechVision Solutions is a pioneering software company specializing in artificial intelligence and cloud-based solutions for enterprise clients. Founded in 2015, we serve over 500 customers across healthcare, finance, and retail sectors.</p>
        
        <h2>Our Products</h2>
        <p>We offer comprehensive solutions: AI Platform, Analytics Engine, Cloud Infrastructure, and Customer Intelligence Suite. Our products help enterprises automate workflows and make data-driven decisions.</p>
        
        <h2>Industries We Serve</h2>
        <p>We serve healthcare, financial services, retail, and manufacturing industries. Our technology has been deployed in 45 countries including USA, Canada, UK, Germany, Japan, and Singapore.</p>
        
        <h2>Careers & Growth</h2>
        <p>We're hiring talented software engineers, data scientists, product managers, and solution architects. Join our growing team of 200+ employees.</p>
        
        <h2>Recent News</h2>
        <p>Recently we launched our new AI Platform v3.0, partnered with major cloud providers, and raised $50M in Series B funding. We also expanded to APAC region.</p>
    </body>
    </html>
    """

def get_mock_pdf_text() -> str:
    """Return mock PDF content for demo"""
    return """
    PRODUCT BROCHURE - TechVision Solutions
    
    Advanced AI Solutions for Global Enterprises
    
    Our Platform offers:
    - Real-time Data Processing
    - Predictive Analytics Engine
    - Machine Learning Models
    - API-First Architecture
    - Enterprise Security
    
    Case Studies:
    - Healthcare: 40% reduction in diagnostic time
    - Finance: 25% fraud detection improvement
    - Retail: 35% inventory optimization
    
    Technical Specifications:
    - Built on cloud infrastructure
    - Supports 10M+ transactions/day
    - 99.99% uptime SLA
    - HIPAA, SOC2 compliant
    
    Deployment Regions: North America, Europe, Asia-Pacific
    
    Support Services: 24/7 enterprise support, dedicated account managers
    """

@app.get("/")
async def root():
    """Health check endpoint"""
    return {"status": "running", "message": "B2B Data Fusion Engine API"}

@app.post("/upload")
async def upload_files(
    html_file: Optional[UploadFile] = File(None),
    pdf_file: Optional[UploadFile] = File(None)
):
    """
    Upload HTML and/or PDF files and extract unified company profile
    """
    try:
        texts = []
        sections_list = []
        
        # Process HTML file
        if html_file:
            html_content = await html_file.read()
            html_text = html_content.decode('utf-8', errors='ignore')
            parsed_html = parse_html(html_text)
            texts.append(parsed_html['text'])
            sections_list.append(parsed_html['sections'])
        else:
            # Use mock HTML
            mock_html = get_mock_html()
            parsed_html = parse_html(mock_html)
            texts.append(parsed_html['text'])
            sections_list.append(parsed_html['sections'])
        
        # Process PDF file
        if pdf_file:
            pdf_content = await pdf_file.read()
            parsed_pdf = parse_pdf(pdf_content)
            texts.append(parsed_pdf['text'])
        else:
            # Use mock PDF
            texts.append(get_mock_pdf_text())
        
        # Extract entities
        entities = extract_entities(texts, sections_list)
        
        # Get company name from title or default
        company_name = sections_list[0].get('title', 'Company') if sections_list else 'Company'
        
        # Build graph
        graph = build_graph(company_name, entities)
        
        # Store for later retrieval
        global graph_data, profile_data
        graph_data = graph
        profile_data = {
            'company_name': company_name,
            'profile': entities,
            'sources_count': len(texts)
        }
        
        return {
            'success': True,
            'company_name': company_name,
            'profile': entities,
            'graph': graph,
            'sources_used': len(texts),
            'message': f'Successfully fused data from {len(texts)} sources'
        }
    
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error processing files: {str(e)}")

@app.get("/graph")
async def get_graph():
    """
    Get graph structure for visualization
    """
    global graph_data
    if not graph_data.get('nodes'):
        return {
            'nodes': [],
            'edges': [],
            'message': 'No data uploaded yet. Please upload files first.'
        }
    
    return graph_data

@app.get("/profile")
async def get_profile():
    """
    Get current company profile
    """
    global profile_data
    if not profile_data:
        return {
            'message': 'No data uploaded yet. Please upload files first.'
        }
    
    return profile_data

@app.get("/demo")
async def demo_endpoint():
    """
    Get demo data without uploading files
    """
    try:
        # Parse mock data
        mock_html = get_mock_html()
        mock_pdf = get_mock_pdf_text()
        
        parsed_html = parse_html(mock_html)
        parsed_pdf = parse_pdf(mock_pdf.encode())
        
        texts = [parsed_html['text'], parsed_pdf['text']]
        sections_list = [parsed_html['sections']]
        
        # Extract entities
        entities = extract_entities(texts, sections_list)
        
        # Build graph
        company_name = parsed_html['sections'].get('title', 'TechVision Solutions')
        graph = build_graph(company_name, entities)
        
        # Store for later retrieval
        global graph_data, profile_data
        graph_data = graph
        profile_data = {
            'company_name': company_name,
            'profile': entities,
            'sources_count': len(texts)
        }
        
        return {
            'success': True,
            'company_name': company_name,
            'profile': entities,
            'graph': graph,
            'sources_used': 2,
            'message': 'Demo data loaded successfully',
            'note': 'This is sample data from mock HTML and PDF'
        }
    
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error generating demo: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
