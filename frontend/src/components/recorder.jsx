/* eslint-disable react/prop-types */
export default function Recorder({ onText }) {
  return (
    <div className="my-3">
      <button className="px-3 py-2 bg-[#7E2E07] text-white rounded hover:bg-[#5E1F03]">
        🎙️ Start Recording
      </button>
    </div>
  );
}
