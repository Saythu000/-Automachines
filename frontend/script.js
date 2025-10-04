function startScraping() {
    const websiteUrl = document.getElementById('websiteUrl').value;
    const sheetUrl = document.getElementById('sheetUrl').value;
    const status = document.getElementById('status');

    // Get selected options
    const options = {
        text: document.getElementById('text').checked,
        links: document.getElementById('links').checked,
        images: document.getElementById('images').checked,
        tables: document.getElementById('tables').checked
    };

    // Validate inputs
    if (!websiteUrl || !sheetUrl) {
        status.innerHTML = '<div style="color: red;">Please fill in both URLs</div>';
        return;
    }

    status.innerHTML = '<div style="color: blue;">Starting scraping...</div>';

    // Send request to backend
    fetch('/scrape', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            website_url: websiteUrl,
            sheet_url: sheetUrl,
            options: options
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            status.innerHTML = '<div style="color: green;">Scraping completed! Data saved to Google Sheet.</div>';
        } else {
            status.innerHTML = '<div style="color: red;">Error: ' + data.error + '</div>';
        }
    })
    .catch(error => {
        status.innerHTML = '<div style="color: red;">Connection error: ' + error + '</div>';
    });
}
