document.addEventListener("DOMContentLoaded", function () {

    console.log("✅ realtime.js loaded");

    const textarea = document.getElementById("review");
    const badge = document.getElementById("result");

    if (!textarea || !badge) {
        console.error("❌ Required elements not found");
        return;
    }

    let timer = null;

    textarea.addEventListener("input", function () {
        clearTimeout(timer);

        const text = this.value.trim();

        if (text.length < 3) {
            badge.innerText = "Waiting...";
            badge.className = "badge bg-secondary fs-4 px-4 py-2";
            return;
        }

        timer = setTimeout(() => {
            fetch("/api/predict/", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ text: text })
            })
            .then(res => res.json())
            .then(data => {
                const sentiment = data.sentiment;
                badge.innerText = sentiment;

                if (sentiment === "Positive") {
                    badge.className = "badge bg-success fs-4 px-4 py-2";
                } else if (sentiment === "Negative") {
                    badge.className = "badge bg-danger fs-4 px-4 py-2";
                } else {
                    badge.className = "badge bg-warning text-dark fs-4 px-4 py-2";
                }
            })
            .catch(err => {
                console.error(err);
                badge.innerText = "Error";
                badge.className = "badge bg-danger fs-4 px-4 py-2";
            });

        }, 400);
    });
});
