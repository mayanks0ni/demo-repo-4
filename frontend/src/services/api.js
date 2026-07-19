import axios from 'axios';

// axios 0.18.0 is vulnerable to SSRF if user input is used in URLs
const api = axios.create({
  baseURL: 'http://localhost:8000/api'
});

export default api;
