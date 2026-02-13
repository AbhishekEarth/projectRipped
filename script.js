const asciiElement = document.getElementById('ascii-output');
const containerElement = document.querySelector('.antigravity-container');

// Configuration
const FPS = 15; // Target frame rate
const FRAME_INTERVAL = 1000 / FPS;

let currentFrameIndex = 0;
let lastDrawTime = 0;
let startTime = 0;

function animate(timestamp) {
    if (!startTime) startTime = timestamp;

    const elapsed = timestamp - lastDrawTime;

    // 1. ASCII Frame Rendering (Locked FPS)
    if (elapsed > FRAME_INTERVAL) {
        lastDrawTime = timestamp - (elapsed % FRAME_INTERVAL);

        // Update Text
        if (typeof ROTATION_DATA !== 'undefined' && ROTATION_DATA.length > 0) {
            asciiElement.textContent = ROTATION_DATA[currentFrameIndex];
            currentFrameIndex = (currentFrameIndex + 1) % ROTATION_DATA.length;
        }
    }

    // 2. Horizontal Sway Physics (Smooth, independent of FPS lock)
    // Using sine wave based on total time
    const swayAmount = 15; // pixels
    const swaySpeed = 0.001;
    const xParams = Math.sin(timestamp * swaySpeed) * swayAmount;

    // Apply sway on top of CSS animation. 
    // Since CSS handles Y transform, we handle X here or combine them.
    // To avoid conflict, let's apply this to the text element or a wrapper?
    // Actually, we can just update the margin or left position, or use a separate transform on the PRE.
    // Let's modify the pre's transform.
    asciiElement.style.marginLeft = `${xParams}px`;

    requestAnimationFrame(animate);
}

// Start Main Loop
requestAnimationFrame(animate);
