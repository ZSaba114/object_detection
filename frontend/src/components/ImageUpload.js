import React, { useState } from "react";
import "../styles/ImageUpload.css";

function ImageUpload() {
  const [image, setImage] = useState(null);
  const [preview, setPreview] = useState(null);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleFileChange = (e) => {
    const file = e.target.files[0];
    if (!file) return;

    setImage(file);
    setPreview(URL.createObjectURL(file));
    setResult(null);
  };

  const handleUpload = async () => {
    if (!image) return;
    setLoading(true);

    const formData = new FormData();
    formData.append("file", image);

    const response = await fetch("http://127.0.0.1:8000/detect/", {
      method: "POST",
      body: formData,
    });

    const blob = await response.blob();
    setResult(URL.createObjectURL(blob));
    setLoading(false);
  };

  return (
    <div className="container">
      <h2 className="title">Object Detection</h2>

      <div className="upload-box">
        <input type="file" accept="image/*" onChange={handleFileChange} />
        <br />
        <button className="button" onClick={handleUpload} disabled={!image || loading}>
          Detect Objects
        </button>
        {loading && <div className="loader"></div>}
      </div>

      <div className="images">
        {preview && (
          <div className="card">
            <img src={preview} alt="Original" />
            <div className="overlay">
              <div className="label">Original Image</div>
            </div>
          </div>
        )}

        {result && (
          <div className="card">
            <img src={result} alt="Detected" />
            <div className="overlay">
              <div className="label">Detected Image</div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

export default ImageUpload;
