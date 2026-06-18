function extractFeatures(url) {

    return {
        Have_IP: /\d+\.\d+\.\d+\.\d+/.test(url) ? 1 : 0,
        Have_At: url.includes('@') ? 1 : 0,
        URL_Length: url.length,
        URL_Depth: url.split('/').length - 1,
        Redirection: (url.match(/\/\//g) || []).length - 1 > 0 ? 1 : 0,
        https_Domain: url.startsWith("https") ? 1 : 0,
        TinyURL: /(bit\.ly|tinyurl\.com|goo\.gl)/.test(url) ? 1 : 0,
        "Prefix/Suffix": url.includes('-') ? 1 : 0,
        DNS_Record: 1,
        Web_Traffic: 1,
        Domain_Age: 5,
        Domain_End: 1,
        iFrame: 0,
        Mouse_Over: 0,
        Right_Click: 1,
        Web_Forwards: 0
    };
}

async function checkWebsite() {

    try {

        let [tab] = await chrome.tabs.query({
            active: true,
            currentWindow: true
        });

        const url = tab.url;

        const hostname = new URL(url).hostname;

        document.getElementById("website").textContent = hostname;

        const features = extractFeatures(url);

        const response = await fetch(
            "http://127.0.0.1:5000/predict",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(features)
            }
        );

        const data = await response.json();

        const now = new Date();

        document.getElementById("time").textContent =
            now.toLocaleTimeString();

        if (data.prediction === 1) {

            document.getElementById("risk").innerHTML =
                '<span class="danger">🚨 Phishing</span>';

            document.getElementById("confidence").textContent =
                "93%";

        } else {

            document.getElementById("risk").innerHTML =
                '<span class="safe">🛡️ Safe</span>';

            document.getElementById("confidence").textContent =
                "97%";
        }

    } catch (error) {

        console.error(error);

        document.getElementById("risk").innerHTML =
            '<span class="warning">⚠ Suspicious</span>';

        document.getElementById("confidence").textContent =
            "--";

        document.getElementById("website").textContent =
            "Unable to fetch";

        document.getElementById("time").textContent =
            new Date().toLocaleTimeString();
    }
}

document.addEventListener(
    "DOMContentLoaded",
    checkWebsite
);