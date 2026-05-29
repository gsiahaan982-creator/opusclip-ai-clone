import React, { useState } from "react";

function App() {
  const [file, setFile] = useState(null);
  const [clipUrl, setClipUrl] = useState("");
  const [captions, setCaptions] = useState("");
  const [loading, setLoading] = useState(false);

  const onFileChange = (event) => {
    setFile(event.target.files[0]);
    setClipUrl("");
    setCaptions("");
  };

  const onUpload = async () => {
    if (!file) {
      alert("Please upload a video file.");
      return;
    }
    setLoading(true);
    const formData = new FormData();
    formData.append("file", file);

    try {
      const res = await fetch("http://localhost:8000/process/", {
        method: "POST",
        body: formData,
      });
      const data = await res.json();
      setClipUrl(`http://localhost:8000${data.clip_url}`);
      setCaptions(data.captions);
    } catch (error) {
      alert("Error uploading or processing video");
      console.error(error);
    }
    setLoading(false);
  };

  return (
    <div style={{ padding: 20, maxWidth: 600, margin: "auto" }}>
      <h1>OpusClip Clone</h1>
      <input type="file" accept="video/*" onChange={onFileChange} />
      <br />
      <button onClick={onUpload} disabled={loading} style={{ marginTop: 10 }}>
        {loading ? "Processing..." : "Get clips in 1 click"}
      </button>

      {clipUrl && (
        <div style={{ marginTop: 30 }}>
          <h3>Clip Video</h3>
          <video controls src={clipUrl} width="100%" />
          <h3>AI Captions</h3>
          <p>{captions}</p>
        </div>
      )}
    </div>
  );
}

export default App;
