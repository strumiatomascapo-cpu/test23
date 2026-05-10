import { useState } from 'react';

export default function App() {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);

  const upload = async () => {
    if (!file) return;

    setLoading(true);

    const formData = new FormData();
    formData.append('file', file);

    try {
      const response = await fetch('http://YOUR_SERVER_IP:8000/master', {
        method: 'POST',
        body: formData
      });

      const blob = await response.blob();
      const url = URL.createObjectURL(blob);

      const a = document.createElement('a');
      a.href = url;
      a.download = 'mastered.wav';
      a.click();
    } catch (err) {
      console.error(err);
      alert('Mastering error');
    }

    setLoading(false);
  };

  return (
    <div className='app'>
      <div className='panel'>
        <h1>Ultimate Mastering AI</h1>
        <p>FIR EQ • LUFS • Stereo Imaging • Saturation</p>

        <input
          type='file'
          accept='.wav,.mp3,.flac'
          onChange={(e) => setFile(e.target.files[0])}
        />

        <button onClick={upload} disabled={loading}>
          {loading ? 'MASTERING...' : 'MASTER TRACK'}
        </button>
      </div>
    </div>
  );
}
