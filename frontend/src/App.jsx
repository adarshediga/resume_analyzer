import { useState } from "react";

export default function App() {
  const [file, setFile] = useState(null);
  const [result, setResult] = useState("");
  const [loading, setLoading] = useState(false);

  const handleAnalyze = () => {
    if (!file) {
      alert("Please upload a resume file first!");
      return;
    }

    setLoading(true);
    setResult(`Analyzing ${file.name}...`);

    // Simulate backend analysis
    setTimeout(() => {
      setLoading(false);
      setResult(`✅ Analysis complete for ${file.name}.\n\nTop Skills: Python, React, AI`);
    }, 2000);
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-900 via-gray-800 to-gray-900 text-white flex flex-col items-center justify-center p-6">
      <h1 className="text-4xl font-bold mb-6 text-center">AI Resume Analyzer</h1>

      <div className="bg-gray-800 p-8 rounded-2xl shadow-xl w-full max-w-md text-center">
        <input
          type="file"
          accept=".pdf,.doc,.docx"
          onChange={(e) => setFile(e.target.files[0])}
          className="block w-full text-sm text-gray-300 file:mr-4 file:py-2 file:px-4 file:rounded-lg file:border-0 file:text-sm file:font-semibold file:bg-indigo-600 file:text-white hover:file:bg-indigo-700 mb-4"
        />

        <button
          onClick={handleAnalyze}
          disabled={loading}
          className="w-full bg-indigo-600 hover:bg-indigo-700 disabled:opacity-50 py-2 px-4 rounded-lg font-semibold transition-all"
        >
          {loading ? "Analyzing..." : "Analyze Resume"}
        </button>

        <pre className="mt-6 text-left whitespace-pre-wrap bg-gray-900 p-4 rounded-lg">
          {result}
        </pre>
      </div>
    </div>
  );
}
