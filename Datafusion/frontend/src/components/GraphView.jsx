import React, { useEffect, useRef } from 'react';
import * as d3 from 'd3';
import '../styles/GraphView.css';

export default function GraphView({ graph, companyName }) {
  const svgRef = useRef();

  useEffect(() => {
    if (!graph || !graph.nodes || graph.nodes.length === 0) {
      return;
    }

    const width = svgRef.current?.clientWidth || 800;
    const height = svgRef.current?.clientHeight || 600;

    // Create D3 simulation
    const simulation = d3.forceSimulation(graph.nodes)
      .force('link', d3.forceLink(graph.edges)
        .id(d => d.id)
        .distance(100))
      .force('charge', d3.forceManyBody().strength(-300))
      .force('center', d3.forceCenter(width / 2, height / 2));

    // Clear previous SVG
    d3.select(svgRef.current).selectAll("*").remove();

    // Create SVG
    const svg = d3.select(svgRef.current)
      .attr('width', width)
      .attr('height', height)
      .attr('style', 'background-color: #f8f9fa;');

    // Add zoom behavior
    const g = svg.append('g');
    
    svg.call(d3.zoom()
      .on('zoom', (event) => {
        g.attr('transform', event.transform);
      }));

    // Create links
    const links = g.selectAll('line')
      .data(graph.edges)
      .enter()
      .append('line')
      .attr('stroke', '#999')
      .attr('stroke-opacity', 0.6)
      .attr('stroke-width', 2)
      .attr('marker-end', 'url(#arrowhead)');

    // Add arrowhead marker
    g.append('defs').append('marker')
      .attr('id', 'arrowhead')
      .attr('markerWidth', 10)
      .attr('markerHeight', 10)
      .attr('refX', 9)
      .attr('refY', 3)
      .attr('orient', 'auto')
      .append('polygon')
      .attr('points', '0 0, 10 3, 0 6')
      .attr('fill', '#999');

    // Create nodes
    const nodes = g.selectAll('circle')
      .data(graph.nodes)
      .enter()
      .append('circle')
      .attr('r', d => d.size || 15)
      .attr('fill', d => d.color || '#999')
      .attr('stroke', '#fff')
      .attr('stroke-width', 2)
      .attr('opacity', 0.9)
      .call(drag(simulation));

    // Add labels
    const labels = g.selectAll('text')
      .data(graph.nodes)
      .enter()
      .append('text')
      .attr('x', 0)
      .attr('y', 0)
      .attr('text-anchor', 'middle')
      .attr('dominant-baseline', 'central')
      .attr('font-size', '12px')
      .attr('fill', '#333')
      .attr('font-weight', 'bold')
      .attr('pointer-events', 'none')
      .text(d => d.label.substring(0, 15));

    // Add tooltip
    nodes.on('mouseover', function(event, d) {
      d3.select(this)
        .transition()
        .duration(200)
        .attr('r', (d.size || 15) * 1.5)
        .attr('stroke-width', 3);
      
      const tooltip = g.append('text')
        .attr('class', 'tooltip')
        .attr('x', event.offsetX)
        .attr('y', event.offsetY - 10)
        .attr('text-anchor', 'middle')
        .attr('font-size', '12px')
        .attr('background-color', '#333')
        .attr('fill', '#fff')
        .text(d.label);
    })
    .on('mouseout', function(event, d) {
      d3.select(this)
        .transition()
        .duration(200)
        .attr('r', d.size || 15)
        .attr('stroke-width', 2);
      
      g.selectAll('.tooltip').remove();
    });

    // Update positions on simulation tick
    simulation.on('tick', () => {
      links
        .attr('x1', d => d.source.x)
        .attr('y1', d => d.source.y)
        .attr('x2', d => d.target.x)
        .attr('y2', d => d.target.y);

      nodes
        .attr('cx', d => d.x)
        .attr('cy', d => d.y);

      labels
        .attr('x', d => d.x)
        .attr('y', d => d.y);
    });

    return () => simulation.stop();
  }, [graph]);

  function drag(simulation) {
    function dragstarted(event, d) {
      if (!event.active) simulation.alphaTarget(0.3).restart();
      d.fx = d.x;
      d.fy = d.y;
    }

    function dragged(event, d) {
      d.fx = event.x;
      d.fy = event.y;
    }

    function dragended(event, d) {
      if (!event.active) simulation.alphaTarget(0);
      d.fx = null;
      d.fy = null;
    }

    return d3.drag()
      .on('start', dragstarted)
      .on('drag', dragged)
      .on('end', dragended);
  }

  return (
    <div className="graph-view">
      <h2>🔗 Entity Relationship Graph</h2>
      <div className="graph-container">
        <svg ref={svgRef}></svg>
      </div>
      <div className="graph-legend">
        <div className="legend-item">
          <span className="legend-color" style={{ backgroundColor: '#1f77b4' }}></span>
          Company
        </div>
        <div className="legend-item">
          <span className="legend-color" style={{ backgroundColor: '#ff7f0e' }}></span>
          Products
        </div>
        <div className="legend-item">
          <span className="legend-color" style={{ backgroundColor: '#2ca02c' }}></span>
          Industries
        </div>
        <div className="legend-item">
          <span className="legend-color" style={{ backgroundColor: '#d62728' }}></span>
          Regions
        </div>
        <div className="legend-item">
          <span className="legend-color" style={{ backgroundColor: '#9467bd' }}></span>
          Hiring
        </div>
      </div>
    </div>
  );
}
