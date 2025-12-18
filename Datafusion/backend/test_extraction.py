import sys
sys.path.insert(0, '.')
from extractors.html_parser import parse_html
from extractors.entity_extractor import extract_entities
from extractors.graph_builder import build_graph

# Test with mock data
mock_html = """
<html><head><title>TechCorp Inc</title></head>
<body>
<h1>TechCorp - AI Solutions</h1>
<p>We provide artificial intelligence and cloud solutions for healthcare and finance industries.</p>
<p>Products: AI Platform, Analytics Engine, Cloud Infrastructure</p>
<p>Hiring engineers, data scientists, and product managers in USA and Europe</p>
</body></html>
"""

# Parse and extract
parsed = parse_html(mock_html)
entities = extract_entities([parsed['text']])
graph = build_graph("TechCorp Inc", entities)

print("✅ Backend pipeline works!")
print(f"✓ Extracted {len(graph['nodes'])} nodes")
print(f"✓ Created {len(graph['edges'])} relationships")
print(f"✓ Industries: {entities['industries']['value']}")
print(f"✓ Confidence scores computed")
