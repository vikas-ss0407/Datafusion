import re
from bs4 import BeautifulSoup
from typing import Dict, List, Optional

class HTMLParser:
    def __init__(self, html_content: str):
        self.soup = BeautifulSoup(html_content, 'html.parser')
        self.text = self.soup.get_text(separator=' ', strip=True)
    
    def extract_text(self) -> str:
        """Extract clean text from HTML"""
        return self.text
    
    def extract_sections(self) -> Dict[str, str]:
        """Extract major sections from HTML"""
        sections = {
            'title': self._get_title(),
            'description': self._get_meta_description(),
            'paragraphs': self._get_paragraphs(),
            'links': self._get_links(),
            'headers': self._get_headers(),
        }
        return sections
    
    def _get_title(self) -> str:
        title_tag = self.soup.find('title')
        return title_tag.get_text(strip=True) if title_tag else ""
    
    def _get_meta_description(self) -> str:
        meta_desc = self.soup.find('meta', attrs={'name': 'description'})
        return meta_desc.get('content', '') if meta_desc else ""
    
    def _get_paragraphs(self) -> str:
        paragraphs = self.soup.find_all('p')
        return ' '.join([p.get_text(strip=True) for p in paragraphs[:5]])
    
    def _get_links(self) -> List[str]:
        links = self.soup.find_all('a', href=True)
        return [link.get_text(strip=True) for link in links if link.get_text(strip=True)]
    
    def _get_headers(self) -> str:
        headers = self.soup.find_all(['h1', 'h2', 'h3'])
        return ' '.join([h.get_text(strip=True) for h in headers])

def parse_html(html_content: str) -> Dict:
    """Main HTML parsing function"""
    parser = HTMLParser(html_content)
    return {
        'text': parser.extract_text(),
        'sections': parser.extract_sections()
    }
