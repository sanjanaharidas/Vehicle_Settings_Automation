
const tsaToggle = document.getElementById("tsa-toggle");
const domeToggle = document.getElementById("dome-toggle");
const saveButton = document.getElementById("save-button");
const statusMessage = document.getElementById("status-message");

saveButton.addEventListener("click", function () {

    const tsaStatus = tsaToggle.checked ? "ON" : "OFF";
    const domeStatus = domeToggle.checked ? "ON" : "OFF";

    statusMessage.textContent =
        "Settings saved! TSA: " + tsaStatus +
        ", Rear Dome Light: " + domeStatus;

});
