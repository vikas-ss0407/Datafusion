import axios from 'axios';

const API_BASE = 'http://localhost:8000';

export const uploadFiles = async (htmlFile, pdfFile) => {
  const formData = new FormData();
  
  if (htmlFile) formData.append('html_file', htmlFile);
  if (pdfFile) formData.append('pdf_file', pdfFile);
  
  try {
    const response = await axios.post(`${API_BASE}/upload`, formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
    return response.data;
  } catch (error) {
    console.error('Upload error:', error);
    throw error;
  }
};

export const getGraph = async () => {
  try {
    const response = await axios.get(`${API_BASE}/graph`);
    return response.data;
  } catch (error) {
    console.error('Graph fetch error:', error);
    throw error;
  }
};

export const getProfile = async () => {
  try {
    const response = await axios.get(`${API_BASE}/profile`);
    return response.data;
  } catch (error) {
    console.error('Profile fetch error:', error);
    throw error;
  }
};

export const getDemo = async () => {
  try {
    const response = await axios.get(`${API_BASE}/demo`);
    return response.data;
  } catch (error) {
    console.error('Demo fetch error:', error);
    throw error;
  }
};
