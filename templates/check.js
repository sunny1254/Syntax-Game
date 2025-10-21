let correctSound, wrongSound;
let audioUnlocked = true;

document.addEventListener("DOMContentLoaded", () => {
    correctSound = document.getElementById("correct_sound");
    wrongSound = document.getElementById("wrong_sound");

    // ปลดล็อกเสียงเมื่อคลิกอะไรก็ได้ครั้งแรก
    document.body.addEventListener("click", unlockAudio, { once: true });
});

function unlockAudio() {
    if (!audioUnlocked) {
        correctSound.play().then(() => {
            correctSound.pause();
            correctSound.currentTime = 0;
            wrongSound.play().then(() => {
                wrongSound.pause();
                wrongSound.currentTime = 0;
                audioUnlocked = true;
                console.log("🔓 Audio unlocked");
            });
        }).catch(err => console.log("Unlock error:", err));
    }
}

async function checkAnswer() {
    const user_code = document.getElementById("user_code").value;
    const btn = document.getElementById("checkBtn");
    btn.disabled = true;

    try {
        const res = await fetch("/check_answer", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({ user_code: user_code })
        });
        const data = await res.json();

        if (data.ok) {
            correctSound.currentTime = 0;
            correctSound.play().catch(e => console.log("play error:", e));
        } else {
            wrongSound.currentTime = 0;
            wrongSound.play().catch(e => console.log("play error:", e));
        }

    } catch (err) {
        console.error("fetch error", err);
    }

    btn.disabled = false;
}
