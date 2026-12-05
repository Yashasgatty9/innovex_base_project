import ChatBox from "./components/Chatbox";
import { Toaster } from "react-hot-toast";

export default function App() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-orange-50 to-yellow-100 flex flex-col">

      {/* Header */}
      <header className="w-full py-8 text-center">
        <h1 className="text-4xl md:text-5xl font-extrabold text-brown-800">
          🪔 Living AI Ancestors
        </h1>
        <p className="mt-2 text-lg text-brown-700 font-medium">
          Seek wisdom from tradition
        </p>
      </header>

      {/* Body */}
      <main className="flex-1 flex justify-center items-start">
        <ChatBox />
      </main>

      {/* Footer */}
      <footer className="text-center py-4 text-sm text-gray-700">
        © 2025 • Cultural AI Preservation
      </footer>

      <Toaster />
    </div>
  );
}
