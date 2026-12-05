/* eslint-disable react/prop-types */
export default function AvatarPlayer({ videoUrl }) {
  return (
    <div className="mt-3 rounded-lg overflow-hidden border border-[#B78A51] bg-[#FFF7E8]">
      {!videoUrl ? (
        <p className="p-4 text-center text-[#7A5E37]">🎥 Avatar will speak here…</p>
      ) : (
        <video src={videoUrl} controls autoPlay className="w-full h-60 object-cover" />
      )}
    </div>
  );
}
