// Get elements from the DOM
const traderSelect = document.getElementById('trader-select');
const riskLevel = document.getElementById('risk-level');
const maxPositions = document.getElementById('max-positions');
const allocation = document.getElementById('allocation');
const stopLoss = document.getElementById('stop-loss');
const takeProfit = document.getElementById('take-profit');
const startButton = document.getElementById('start-button');
const stopButton = document.getElementById('stop-button');
const status = document.getElementById('status');

// Handle Start Copying
startButton.addEventListener('click', () => {
    const config = {
        trader: traderSelect.value,
        risk: riskLevel.value,
        maxPositions: parseInt(maxPositions.value),
        allocation: parseFloat(allocation.value),
        stopLoss: stopLoss.checked,
        takeProfit: takeProfit.checked
    };

    // Simulate starting the bot
    console.log("Copy Bot Started with settings:", config);
    status.textContent = `✅ Started copying ${config.trader} with ${config.risk} risk level.`;
    status.style.color = "#10b981"; // green
});

// Handle Stop Copying
stopButton.addEventListener('click', () => {
    // Simulate stopping the bot
    console.log("Copy Bot Stopped.");
    status.textContent = "⛔ Copying stopped.";
    status.style.color = "#ef4444"; // red
});
