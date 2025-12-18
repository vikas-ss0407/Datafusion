import networkx as nx
from typing import Dict, List, Tuple

class GraphBuilder:
    def __init__(self, company_name: str = "Company"):
        self.graph = nx.DiGraph()
        self.company_name = company_name
        self.add_company_node()
    
    def add_company_node(self):
        """Add central company node"""
        self.graph.add_node(
            'company',
            label=self.company_name,
            type='company',
            color='#1f77b4',
            size=30
        )
    
    def add_products(self, products: List[str]):
        """Add product nodes and relationships"""
        for i, product in enumerate(products):
            node_id = f'product_{i}'
            self.graph.add_node(
                node_id,
                label=product,
                type='product',
                color='#ff7f0e',
                size=20
            )
            self.graph.add_edge('company', node_id, type='OFFERS')
    
    def add_industries(self, industries: List[str]):
        """Add industry nodes and relationships"""
        for i, industry in enumerate(industries):
            node_id = f'industry_{i}'
            self.graph.add_node(
                node_id,
                label=industry,
                type='industry',
                color='#2ca02c',
                size=20
            )
            self.graph.add_edge('company', node_id, type='SERVES')
    
    def add_regions(self, regions: List[str]):
        """Add region nodes and relationships"""
        for i, region in enumerate(regions):
            node_id = f'region_{i}'
            self.graph.add_node(
                node_id,
                label=region,
                type='region',
                color='#d62728',
                size=20
            )
            self.graph.add_edge('company', node_id, type='OPERATES_IN')
    
    def add_hiring_focus(self, roles: List[str]):
        """Add hiring focus nodes"""
        if roles:
            hiring_node = 'hiring'
            self.graph.add_node(
                hiring_node,
                label='Hiring Focus',
                type='hiring',
                color='#9467bd',
                size=20
            )
            self.graph.add_edge('company', hiring_node, type='HIRING_FOR')
            
            for i, role in enumerate(roles):
                role_node = f'role_{i}'
                self.graph.add_node(
                    role_node,
                    label=role,
                    type='role',
                    color='#bcbd22',
                    size=15
                )
                self.graph.add_edge(hiring_node, role_node, type='INCLUDES')
    
    def add_events(self, events: List[str]):
        """Add event nodes"""
        for i, event in enumerate(events):
            node_id = f'event_{i}'
            self.graph.add_node(
                node_id,
                label=event[:40] + '...' if len(event) > 40 else event,
                type='event',
                color='#17becf',
                size=15
            )
            self.graph.add_edge('company', node_id, type='HAD_EVENT')
    
    def get_nodes(self) -> List[Dict]:
        """Get all nodes for visualization"""
        nodes = []
        for node_id, attrs in self.graph.nodes(data=True):
            nodes.append({
                'id': node_id,
                'label': attrs.get('label', node_id),
                'type': attrs.get('type', 'unknown'),
                'color': attrs.get('color', '#999999'),
                'size': attrs.get('size', 15)
            })
        return nodes
    
    def get_edges(self) -> List[Dict]:
        """Get all edges for visualization"""
        edges = []
        for source, target, attrs in self.graph.edges(data=True):
            edges.append({
                'source': source,
                'target': target,
                'type': attrs.get('type', 'RELATES_TO')
            })
        return edges
    
    def get_graph_data(self) -> Dict:
        """Get complete graph data"""
        return {
            'nodes': self.get_nodes(),
            'edges': self.get_edges()
        }

def build_graph(company_name: str, entities: Dict) -> Dict:
    """Build graph from extracted entities"""
    builder = GraphBuilder(company_name)
    
    if entities.get('products', {}).get('value'):
        builder.add_products(entities['products']['value'])
    
    if entities.get('industries', {}).get('value'):
        builder.add_industries(entities['industries']['value'])
    
    if entities.get('regions', {}).get('value'):
        builder.add_regions(entities['regions']['value'])
    
    if entities.get('hiring_focus', {}).get('value'):
        builder.add_hiring_focus(entities['hiring_focus']['value'])
    
    if entities.get('recent_events', {}).get('value'):
        builder.add_events(entities['recent_events']['value'])
    
    return builder.get_graph_data()
