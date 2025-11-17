console.log("Frontend connected successfully!");

document.getElementById("analyzeBtn")?.addEventListener("click", () => {
  const fileInput = document.getElementById("resumeInput");
  const resultBox = document.getElementById("result");

  if (!fileInput.files.length) {
    alert("Please upload a resume file first!");
    return;
  }

  const file = fileInput.files[0];
  resultBox.textContent = `Analyzing ${file.name}... (demo mode)`;

  // You’ll replace this with backend API call later
  setTimeout(() => {
    resultBox.textContent = `✅ Analysis complete for ${file.name}.\n\nTop Skills: Python, React, AI`;
  }, 2000);
});
