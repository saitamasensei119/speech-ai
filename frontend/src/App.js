import React, { useState, useRef } from 'react';

function App() {
  const [file, setFile] = useState(null);
  const [recordedFile, setRecordedFile] = useState(null);
  const [referenceText, setReferenceText] = useState('Hello world, this is a test.');
  const [responseData, setResponseData] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [recording, setRecording] = useState(false);
  const [mediaSupported, setMediaSupported] = useState(typeof navigator !== 'undefined' && !!navigator.mediaDevices && !!navigator.mediaDevices.getUserMedia);
  const mediaRecorderRef = useRef(null);
  const streamRef = useRef(null);
  const audioChunksRef = useRef([]);

  async function handleSubmit(event) {
    event.preventDefault();

    const uploadFile = recordedFile || file;
    if (!uploadFile) {
      setError('Vui lòng chọn file audio hoặc ghi âm mic trước khi gửi.');
      return;
    }

    setLoading(true);
    setError(null);
    setResponseData(null);

    const formData = new FormData();
    formData.append('file', uploadFile);
    formData.append('reference_text', referenceText);

    try {
      const res = await fetch('/assess', {
        method: 'POST',
        body: formData,
      });

      if (!res.ok) {
        const body = await res.json().catch(() => null);
        throw new Error(body?.detail || 'Lỗi khi gọi API.');
      }

      const data = await res.json();
      setResponseData(data);
    } catch (err) {
      setError(err.message || 'Không thể kết nối với API.');
    } finally {
      setLoading(false);
    }
  }

  function handleFileChange(event) {
    setFile(event.target.files?.[0] || null);
    setRecordedFile(null);
    setResponseData(null);
    setError(null);
  }

  async function startRecording() {
    if (!mediaSupported) {
      setError('Trình duyệt không hỗ trợ ghi âm mic.');
      return;
    }

    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      audioChunksRef.current = [];
      const mediaRecorder = new MediaRecorder(stream);
      mediaRecorderRef.current = mediaRecorder;

      mediaRecorder.ondataavailable = (event) => {
        if (event.data.size > 0) {
          audioChunksRef.current.push(event.data);
        }
      };

      mediaRecorder.onstop = () => {
        const supportedType = MediaRecorder.isTypeSupported('audio/ogg;codecs=opus')
          ? 'audio/ogg;codecs=opus'
          : MediaRecorder.isTypeSupported('audio/ogg')
          ? 'audio/ogg'
          : 'audio/webm';
        const extension = supportedType.includes('ogg') ? 'ogg' : 'webm';
        const blob = new Blob(audioChunksRef.current, { type: supportedType });
        const recorded = new File([blob], `recording.${extension}`, { type: supportedType });
        setRecordedFile(recorded);
        setFile(null);
        setRecording(false);
      };

      mediaRecorder.start();
      streamRef.current = stream;
      setRecording(true);
      setError(null);
      setResponseData(null);
    } catch (err) {
      setError('Không thể truy cập microphone: ' + err.message);
    }
  }

  function stopRecording() {
    const mediaRecorder = mediaRecorderRef.current;
    if (mediaRecorder && mediaRecorder.state !== 'inactive') {
      mediaRecorder.stop();
    }

    if (streamRef.current) {
      streamRef.current.getTracks().forEach((track) => track.stop());
      streamRef.current = null;
    }
  }

  function renderResult() {
    if (!responseData) return null;

    if (!responseData.success) {
      return <div className="result error">{responseData.error || 'Đánh giá thất bại.'}</div>;
    }

    return (
      <div className="result success">
        <h3>Kết quả đánh giá</h3>
        <p><strong>Văn bản nhận dạng:</strong> {responseData.recognized_text}</p>
        <p><strong>Văn bản tham chiếu:</strong> {responseData.reference_text}</p>
        <div className="scores">
          <div><strong>Accuracy:</strong> {responseData.pronunciation_result.accuracy_score}</div>
          <div><strong>Pronunciation:</strong> {responseData.pronunciation_result.pronunciation_score}</div>
          <div><strong>Completeness:</strong> {responseData.pronunciation_result.completeness_score}</div>
          <div><strong>Fluency:</strong> {responseData.pronunciation_result.fluency_score}</div>
        </div>
        <div className="words">
          <h4>Chi tiết từ</h4>
          {responseData.pronunciation_result.words.map((word, index) => (
            <div className="word-item" key={index}>
              <div className="word-title">{word.word} — {word.accuracy_score}</div>
              <div className="phonemes">
                {word.phonemes.map((phoneme, pIndex) => (
                  <span className="phoneme" key={pIndex}>
                    {phoneme.phoneme}: {phoneme.accuracy_score}
                  </span>
                ))}
              </div>
            </div>
          ))}
        </div>
      </div>
    );
  }

  return (
    <div className="app-container">
      <header>
        <h1>Pronunciation Assessment</h1>
        <p>Ghi âm mic hoặc upload audio rồi gửi tới API tại http://localhost:8000/assess.</p>
      </header>

      <form className="upload-form" onSubmit={handleSubmit}>
        <label>
          Chọn file audio:
          <input
            type="file"
            accept="audio/*"
            onChange={handleFileChange}
          />
        </label>

        <div className="record-controls">
          <button type="button" onClick={startRecording} disabled={recording || loading}>
            Bắt đầu ghi âm mic
          </button>
          <button type="button" onClick={stopRecording} disabled={!recording}>
            Dừng ghi âm
          </button>
          {recordedFile && <div className="recorded-file">Đã ghi âm: {recordedFile.name}</div>}
        </div>

        <label>
          Câu mẫu:
          <textarea
            value={referenceText}
            onChange={(e) => setReferenceText(e.target.value)}
            rows={4}
          />
        </label>

        <button type="submit" disabled={loading}>
          {loading ? 'Đang gửi...' : 'Gửi và Đánh giá'}
        </button>
      </form>

      {error && <div className="error-message">{error}</div>}

      {renderResult()}
    </div>
  );
}

export default App;
