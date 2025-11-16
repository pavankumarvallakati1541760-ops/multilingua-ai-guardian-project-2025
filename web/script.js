const sendBtn = document.getElementById("sendBtn");
const fileInput = document.getElementById("audioFile");
const resultPre = document.getElementById("result");
const replyAudio = document.getElementById("replyAudio");

sendBtn.onclick = async () => {
  const file = fileInput.files[0];
  if (!file) {
    alert("Please select an audio file first.");
    return;
  }

  const formData = new FormData();
  formData.append("file", file);

  resultPre.textContent = "Sending to backend...";

  try {
    const res = await fetch("http://127.0.0.1:8000/pipeline", {
      method: "POST",
      body: formData,
    });

    if (!res.ok) {
      resultPre.textContent = "Error from backend: " + res.status;
      return;
    }

    const data = await res.json();
    resultPre.textContent = JSON.stringify(data, null, 2);

    // If TTS file returned, set audio source
    if (data.tts_file) {
      replyAudio.src = `http://127.0.0.1:8000/tts/${data.tts_file}`;
      replyAudio.load();
      // optional: auto play
      // replyAudio.play();
    }
  } catch (err) {
    console.error(err);
    resultPre.textContent = "Network or server error.";
  }
};
