document.getElementById('uploadForm').addEventListener('submit', function(e) {
    e.preventDefault();

    const fileInput = document.getElementById('fileInput');
    const resultDiv = document.getElementById('result');
    const loadingDiv = document.getElementById('loading');

    if (!fileInput.files[0]) {
        resultDiv.innerHTML = '<p style="color: red;">Please select an image file.</p>';
        return;
    }

    const formData = new FormData();
    formData.append('image', fileInput.files[0]);

    resultDiv.innerHTML = '';
    loadingDiv.style.display = 'block';

    fetch('/api/predict', {
        method: 'POST',
        body: formData
    })
    .then(response => response.json())
    .then(data => {
        loadingDiv.style.display = 'none';
        if (data.error) {
            resultDiv.innerHTML = `<p style="color: red;">Error: ${data.error}</p>`;
        } else {
            resultDiv.innerHTML = `<p>The model predicts that this MRI image is from a <strong>${data.prediction}</strong> patient.</p>`;
        }
    })
    .catch(error => {
        loadingDiv.style.display = 'none';
        resultDiv.innerHTML = `<p style="color: red;">An error occurred: ${error.message}</p>`;
    });
});
