import axios from "axios";

const API = import.meta.env.VITE_BACKEND_URL;

export const askGuru = async (text) => {
  return await axios.post(`${API}/ask`, { user_text: text });
};

export const generateArt = async (prompt) => {
  return await axios.get(`${API}/generate-image?prompt=${encodeURIComponent(prompt)}`);
};

export const transcribeAudio = async (file) => {
  const formData = new FormData();
  formData.append("file", file);
  return await axios.post(`${API}/transcribe`, formData);
};
