/* eslint-disable react/prop-types */
import { useState } from "react";
import { askGuru } from "../api.js";
import Recorder from "./recorder";
import AvatarPlayer from "./avatarplayer";
import toast from "react-hot-toast";

export default function ChatBox() {
  const [text, setText] = useState("");
  const [messages, setMessages] = useState([]);
  const [videoUrl, setVideoUrl] = useState(null);

  const sendMessage = async () => {
    if (!text.trim()) return;

    setMessages((prev) => [...prev, { from: "user", text }]);
    const userMessage = text;
    setText("");

    try {
      const res = await askGuru(userMessage);
      const reply = res.data.answer;
      const videoMeta = res.data.video_meta;

      setMessages((prev) => [...prev, { from: "ai", text: reply }]);
      setVideoUrl(videoMeta?.video_url);
    } catch (err) {
      console.error(err);
      toast.error("Something went wrong. Please try again.");
    }
  };

  return (
    <div className="scroll-bg golden-border w-full max-w-3xl mx-auto p-6 md:p-8 my-5 bg-opacity-90 shadow-xl rounded-md">

      <h2 className="text-center text-3xl font-semibold mb-4 text-[#3b2408]">
        Living Knowledge
      </h2>
      <p className="text-center text-sm text-[#5b4630] mb-4 tracking-wide">
        Ask, explore, preserve the wisdom of arts & culture.
      </p>

      {/* Chat Window */}
      <div className="h-72 overflow-y-auto bg-[#fff6e6] bg-opacity-90 border border-[#c9a063] rounded-md p-3 shadow-inner">
        {messages.map((m, i) => (
          <div
            key={i}
            className={`p-2 my-2 rounded-md max-w-[80%] text-sm ${
              m.from === "user"
                ? "bg-[#e0c9a0] ml-auto text-right"
                : "bg-[#fff3ce] mr-auto text-left border border-[#d7b17c]"
            }`}
          >
            {m.text}
          </div>
        ))}
      </div>

      {/* Voice Recorder */}
      <div className="mt-4">
        <Recorder onText={(txt) => setText(txt)} />
      </div>

      {/* Avatar Player */}
      <div className="mt-4 border-t border-[#c9a063] pt-4">
        <AvatarPlayer videoUrl={videoUrl} />
      </div>

      {/* Input + Send Button */}
      <div className="flex gap-3 mt-4">
        <input
          className="flex-1 p-2 bg-[#fffdf7] border border-[#c9a063] rounded-md placeholder-[#8e7b61]"
          value={text}
          onChange={(e) => setText(e.target.value)}
          placeholder="Ask about art, culture, history..."
        />
        <button
          onClick={sendMessage}
          className="px-4 py-2 bg-[#3b2408] text-white rounded-md shadow hover:bg-[#5e4020]"
        >
          Send
        </button>
      </div>
    </div>
  );
}
