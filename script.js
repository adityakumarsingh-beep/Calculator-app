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