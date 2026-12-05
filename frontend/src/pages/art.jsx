import { useState } from "react";
import { generateArt } from "../api.js";

const STYLES = ["Warli", "Madhubani", "Pattachitra", "Kathakali"];

export default function Art() {
  const [style, setStyle] = useState(STYLES[0]);
  const [prompt, setPrompt] = useState("");
  const [imgUrl, setImgUrl] = useState(null);
  const [loading, setLoading] = useState(false);

  const createArt = async () => {
    if (!prompt.trim()) return;
    setLoading(true);
    const artPrompt = `${style} style: ${prompt}`;
    
    try {
      const res = await generateArt(artPrompt);
      setImgUrl(res.data.image_url);
    } catch (err) {
      console.error(err);
      alert("Error generating art!");
    }
    
    setLoading(false);
  };

  return (
    <div className="text-white w-full max-w-3xl mx-auto p-6">
      <h2 className="text-3xl font-bold mb-4">🎨 Art Generator</h2>

      <select
        className="w-full p-2 rounded bg-gray-800 border mb-3"
        value={style}
        onChange={(e) => setStyle(e.target.value)}
      >
        {STYLES.map((s) => (
          <option key={s}>{s}</option>
        ))}
      </select>

      <input
        type="text"
        className="w-full p-3 border rounded text-black"
        placeholder="Describe what you want to draw..."
        value={prompt}
        onChange={(e) => setPrompt(e.target.value)}
      />

      <button
        className="mt-3 w-full bg-green-600 p-3 rounded text-white text-lg hover:bg-green-700"
        onClick={createArt}
      >
        {loading ? "Generating..." : "Create Art 🎨"}
      </button>

      {imgUrl && (
        <div className="mt-6">
          <img src={imgUrl} alt="Generated Art" className="rounded shadow-lg" />
        </div>
      )}
    </div>
  );
}
