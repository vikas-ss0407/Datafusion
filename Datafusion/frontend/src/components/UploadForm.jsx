import React, { useState } from 'react';
import { uploadFiles, getDemo } from '../api';
import '../styles/UploadForm.css';

export default function UploadForm({ onSuccess, onLoading }) {
  const [htmlFile, setHtmlFile] = useState(null);
  const [pdfFile, setPdfFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleFileChange = (e, setFile) => {
    setFile(e.target.files[0] || null);
    setError(null);
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    if (!htmlFile && !pdfFile) {
      setError('Please upload at least one file (HTML or PDF)');
      return;
    }

    setLoading(true);
    onLoading(true);
    
    try {
      const data = await uploadFiles(htmlFile, pdfFile);
      setHtmlFile(null);
      setPdfFile(null);
      onSuccess(data);
    } catch (err) {
      setError(err.message || 'Upload failed. Please check your files and try again.');
    } finally {
      setLoading(false);
      onLoading(false);
    }
  };

  const handleDemo = async () => {
    setLoading(true);
    onLoading(true);
    
    try {
      const data = await getDemo();
      onSuccess(data);
    } catch (err) {
      setError('Failed to load demo data. Make sure backend is running.');
    } finally {
      setLoading(false);
      onLoading(false);
    }
  };

  return (
    <div className="upload-form">
      <h2>📤 Upload Company Documents</h2>
      
      <form onSubmit={handleSubmit}>
        <div className="file-inputs">
          <div className="input-group">
            <label htmlFor="html-input">
              <span className="icon">📄</span>
              HTML File
            </label>
            <input
              id="html-input"
              type="file"
              accept=".html"
              onChange={(e) => handleFileChange(e, setHtmlFile)}
              disabled={loading}
            />
            {htmlFile && <p className="file-name">✓ {htmlFile.name}</p>}
          </div>

          <div className="input-group">
            <label htmlFor="pdf-input">
              <span className="icon">📕</span>
              PDF File
            </label>
            <input
              id="pdf-input"
              type="file"
              accept=".pdf"
              onChange={(e) => handleFileChange(e, setPdfFile)}
              disabled={loading}
            />
            {pdfFile && <p className="file-name">✓ {pdfFile.name}</p>}
          </div>
        </div>

        {error && <div className="error-message">⚠️ {error}</div>}

        <div className="button-group">
          <button 
            type="submit" 
            disabled={loading}
            className="btn btn-primary"
          >
            {loading ? '⏳ Processing...' : '🚀 Analyze'}
          </button>
          
          <button
            type="button"
            onClick={handleDemo}
            disabled={loading}
            className="btn btn-secondary"
          >
            {loading ? '⏳ Loading...' : '📋 Load Demo'}
          </button>
        </div>
      </form>

      <div className="upload-info">
        <p>💡 Upload HTML website dump and/or PDF brochure to extract company insights</p>
        <p>Or click "Load Demo" to see sample data in action</p>
      </div>
    </div>
  );
}
