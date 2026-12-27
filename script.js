function press(value) {
    document.getElementById("screen").value += value;
}

function calculate() {
    let result = eval(document.getElementById("screen").value);
    document.getElementById("screen").value = result;
}

function clearScreen() {
    document.getElementById("screen").value = "";
}

function deleteLast() {
    let current = document.getElementById("screen").value;
    document.getElementById("screen").value = current.slice(0, -1);
}

function changeHeading() {
    document.getElementById("heading").innerText = "DOM is Working!";
}

function changeColor() {
    document.getElementById("heading").style.color = "red";
}

document.getElementById("heading").addEventListener("click", function() {
    alert("Hello Aditya! You clicked the heading.");
});