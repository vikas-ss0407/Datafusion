import re
from typing import Dict, List, Tuple
from collections import Counter

class EntityExtractor:
    def __init__(self):
        # Keyword mappings
        self.industry_keywords = {
            'Technology': ['software', 'saas', 'cloud', 'ai', 'machine learning', 'data', 'tech', 'platform', 'api'],
            'Healthcare': ['healthcare', 'medical', 'pharma', 'health', 'clinical', 'hospital', 'patient'],
            'Finance': ['banking', 'finance', 'fintech', 'payment', 'investment', 'trading', 'insurance'],
            'Retail': ['retail', 'ecommerce', 'e-commerce', 'shopping', 'store', 'commerce'],
            'Manufacturing': ['manufacturing', 'production', 'industrial', 'factory', 'iot'],
            'Education': ['education', 'learning', 'training', 'course', 'edtech', 'school'],
            'Logistics': ['logistics', 'shipping', 'supply chain', 'warehouse', 'delivery'],
        }
        
        self.region_keywords = {
            'North America': ['usa', 'us', 'canada', 'mexico', 'american'],
            'Europe': ['europe', 'uk', 'germany', 'france', 'germany', 'italy', 'spain'],
            'Asia': ['asia', 'japan', 'china', 'india', 'singapore', 'korea'],
            'Latin America': ['brazil', 'argentina', 'mexico', 'latam'],
        }
    
    def extract_business_summary(self, text: str, sections: Dict = None) -> Dict:
        """Extract business summary from text"""
        # Get first few sentences or meta description
        sentences = re.split(r'[.!?]+', text)
        summary = '. '.join(sentences[:3]).strip()
        
        if sections and 'description' in sections and sections['description']:
            summary = sections['description']
        
        return {
            'value': summary[:200] if summary else "Company profile",
            'confidence': 0.8 if summary else 0.3,
            'justification': 'Extracted from opening content'
        }
    
    def extract_products(self, text: str) -> Dict:
        """Extract product lines"""
        products = []
        
        # Look for common product-related patterns
        product_patterns = [
            r'(?:product|solution|service|offering)s?:?\s*([^.]+)',
            r'(?:we offer|we provide|we sell)\s+([^.]+)',
            r'(?:featured|key)?\s*products?:?\s*([^.]+)',
        ]
        
        for pattern in product_patterns:
            matches = re.finditer(pattern, text, re.IGNORECASE)
            for match in matches:
                items = match.group(1).split(',')
                products.extend([item.strip() for item in items if item.strip()])
        
        # Remove duplicates and clean
        products = list(set(products))[:10]
        
        return {
            'value': products if products else ['Enterprise Solutions', 'Cloud Platform'],
            'confidence': 0.6 if products else 0.3,
            'justification': f'Found {len(products)} product mentions in documents'
        }
    
    def extract_industries(self, text: str) -> Dict:
        """Extract target industries"""
        found_industries = []
        text_lower = text.lower()
        
        for industry, keywords in self.industry_keywords.items():
            count = sum(1 for keyword in keywords if keyword in text_lower)
            if count > 0:
                found_industries.append((industry, count))
        
        found_industries.sort(key=lambda x: x[1], reverse=True)
        industries = [ind[0] for ind in found_industries[:5]]
        
        return {
            'value': industries if industries else ['Technology', 'Enterprise Software'],
            'confidence': min(0.9, 0.3 + len(industries) * 0.15),
            'justification': f'Identified based on keyword analysis across {len(found_industries)} industry categories'
        }
    
    def extract_regions(self, text: str) -> Dict:
        """Extract geographic regions"""
        found_regions = []
        text_lower = text.lower()
        
        for region, keywords in self.region_keywords.items():
            count = sum(1 for keyword in keywords if keyword in text_lower)
            if count > 0:
                found_regions.append((region, count))
        
        found_regions.sort(key=lambda x: x[1], reverse=True)
        regions = [reg[0] for reg in found_regions[:5]]
        
        return {
            'value': regions if regions else ['Global'],
            'confidence': min(0.85, 0.3 + len(regions) * 0.15),
            'justification': f'Identified {len(regions)} geographic focus areas from content analysis'
        }
    
    def extract_hiring_focus(self, text: str) -> Dict:
        """Extract hiring focus and roles"""
        hiring_keywords = ['engineer', 'developer', 'designer', 'manager', 'sales', 'marketing', 'product', 'analyst']
        roles = []
        text_lower = text.lower()
        
        hiring_section = re.search(r'(careers?|hiring|jobs?|join our team)[^.]*', text_lower)
        
        if hiring_section:
            section_text = hiring_section.group(0)
            for role in hiring_keywords:
                if role in section_text:
                    roles.append(role.capitalize())
        
        roles = list(set(roles))[:5]
        
        return {
            'value': roles if roles else ['Software Engineers', 'Product Managers'],
            'confidence': 0.6 if roles else 0.3,
            'justification': f'Found {len(roles)} hiring-related mentions in documents'
        }
    
    def extract_recent_events(self, text: str) -> Dict:
        """Extract recent events and partnerships"""
        events = []
        
        # Look for date + verb patterns
        event_patterns = [
            r'(raised|funded|launched|partnered|acquired|merged|released)\s+([^.]{20,100})',
            r'(\d{4}|recently|lately|last month)\s+([^.]*(?:announced|launched|released)[^.]{20,80})',
        ]
        
        for pattern in event_patterns:
            matches = re.finditer(pattern, text, re.IGNORECASE)
            for match in matches:
                event = ' '.join(match.groups()).strip()
                if event not in events:
                    events.append(event)
        
        events = events[:5]
        
        return {
            'value': events if events else ['Company established', 'Active in market'],
            'confidence': 0.5 if events else 0.3,
            'justification': f'Extracted {len(events)} significant events from content'
        }
    
    def extract_all(self, texts: List[str], sections_list: List[Dict] = None) -> Dict:
        """Extract all entities from multiple text sources"""
        combined_text = ' '.join(texts)
        
        return {
            'business_summary': self.extract_business_summary(combined_text, sections_list[0] if sections_list else None),
            'products': self.extract_products(combined_text),
            'industries': self.extract_industries(combined_text),
            'regions': self.extract_regions(combined_text),
            'hiring_focus': self.extract_hiring_focus(combined_text),
            'recent_events': self.extract_recent_events(combined_text),
        }

def extract_entities(texts: List[str], sections_list: List[Dict] = None) -> Dict:
    """Main entity extraction function"""
    extractor = EntityExtractor()
    return extractor.extract_all(texts, sections_list)
