import React from 'react';
import '../styles/SummaryCard.css';

export default function SummaryCard({ title, data, icon }) {
  if (!data) return null;

  const { value, confidence, justification } = data;
  
  const getConfidenceColor = (conf) => {
    if (conf >= 0.8) return '#2ecc71';
    if (conf >= 0.6) return '#f39c12';
    return '#e74c3c';
  };

  const renderValue = (val) => {
    if (Array.isArray(val)) {
      return (
        <ul className="value-list">
          {val.map((item, idx) => (
            <li key={idx} className="value-item">
              {item}
            </li>
          ))}
        </ul>
      );
    }
    return <p className="value-text">{val}</p>;
  };

  return (
    <div className="summary-card">
      <div className="card-header">
        <h3>{icon} {title}</h3>
        <div className="confidence-badge" style={{ backgroundColor: getConfidenceColor(confidence) }}>
          {(confidence * 100).toFixed(0)}%
        </div>
      </div>

      <div className="card-content">
        {renderValue(value)}
      </div>

      <div className="card-footer">
        <p className="justification">
          <span className="label">Source:</span> {justification}
        </p>
      </div>
    </div>
  );
}
