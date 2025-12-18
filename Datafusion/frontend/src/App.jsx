import React, { useState } from 'react';
import UploadForm from './components/UploadForm';
import SummaryCard from './components/SummaryCard';
import GraphView from './components/GraphView';
import './App.css';

export default function App() {
  const [profileData, setProfileData] = useState(null);
  const [graphData, setGraphData] = useState(null);
  const [companyName, setCompanyName] = useState(null);
  const [loading, setLoading] = useState(false);
  const [sourcesCount, setSourcesCount] = useState(0);

  const handleUploadSuccess = (data) => {
    setCompanyName(data.company_name);
    setProfileData(data.profile);
    setGraphData(data.graph);
    setSourcesCount(data.sources_used);
  };

  const handleLoading = (isLoading) => {
    setLoading(isLoading);
  };

  return (
    <div className="app">
      <header className="app-header">
        <div className="header-content">
          <h1>🔄 B2B Data Fusion Engine</h1>
          <p>Multi-source company intelligence extraction & visualization</p>
        </div>
      </header>

      <main className="app-main">
        <div className="container">
          {/* Upload Section */}
          <section className="upload-section">
            <UploadForm onSuccess={handleUploadSuccess} onLoading={handleLoading} />
          </section>

          {/* Results Section */}
          {profileData && (
            <>
              {/* Company Header */}
              <section className="company-header">
                <h1>{companyName}</h1>
                <div className="metadata">
                  <span className="badge">📊 Fused from {sourcesCount} sources</span>
                </div>
              </section>

              {/* Summary Cards */}
              <section className="summary-section">
                <h2>📋 Unified Company Profile</h2>
                <div className="cards-grid">
                  <SummaryCard
                    title="Business Summary"
                    data={profileData.business_summary}
                    icon="🏢"
                  />
                  <SummaryCard
                    title="Products & Solutions"
                    data={profileData.products}
                    icon="📦"
                  />
                  <SummaryCard
                    title="Target Industries"
                    data={profileData.industries}
                    icon="🏭"
                  />
                  <SummaryCard
                    title="Geographic Presence"
                    data={profileData.regions}
                    icon="🌍"
                  />
                  <SummaryCard
                    title="Hiring Focus"
                    data={profileData.hiring_focus}
                    icon="👥"
                  />
                  <SummaryCard
                    title="Recent Events"
                    data={profileData.recent_events}
                    icon="📰"
                  />
                </div>
              </section>

              {/* Graph Visualization */}
              {graphData && (
                <section className="graph-section">
                  <GraphView graph={graphData} companyName={companyName} />
                </section>
              )}
            </>
          )}

          {/* Empty State */}
          {!profileData && !loading && (
            <div className="empty-state">
              <div className="empty-icon">📁</div>
              <p>Upload documents or load demo to get started</p>
            </div>
          )}
        </div>
      </main>

      <footer className="app-footer">
        <p>B2B Data Fusion Engine | Powered by FastAPI + React | © 2025 Hackathon MVP</p>
      </footer>
    </div>
  );
}
