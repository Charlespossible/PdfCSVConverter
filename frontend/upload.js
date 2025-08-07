const uploadBtn = document.getElementById('uploadBtn');
const fileInput = document.getElementById('fileInput');
const statusDiv = document.getElementById('status');
const linksDiv = document.getElementById('links');

const API_BASE = 'http://127.0.0.1:8000/upload';

uploadBtn.addEventListener('click', async () => {
  linksDiv.innerHTML = '';
  statusDiv.textContent = 'Uploading...';

  const file = fileInput.files[0];
  if (!file) {
    statusDiv.textContent = 'Please select a PDF file.';
    return;
  }

  const formData = new FormData();
  formData.append('file', file);

  try {
    const res = await fetch(`${API_BASE}/waec`, {
      method: 'POST',
      body: formData,
    });
    const data = await res.json();
    statusDiv.textContent = 'Processing...';
    pollStatus(data.task_id);
  } catch (err) {
    statusDiv.textContent = 'Upload failed.';
  }
});

async function pollStatus(taskId) {
  const interval = setInterval(async () => {
    try {
      const res = await fetch(`${API_BASE}/status/${taskId}`);
      const data = await res.json();
      if (data.status === 'completed') {
        clearInterval(interval);
        statusDiv.textContent = 'Completed!';
        linksDiv.innerHTML = `
          <a href="${API_BASE}/download/${taskId}.xls">Download XLS</a><br/>
          <a href="${API_BASE}/download/${taskId}.csv">Download CSV</a>
        `;
      }
    } catch (err) {
      clearInterval(interval);
      statusDiv.textContent = 'Error checking status.';
    }
  }, 2000);
}