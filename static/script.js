const resultInput = document.getElementById('result');

function appendValue(value) {
    resultInput.value += value;
}

function clearDisplay() {
    resultInput.value = '';
}

function backspace() {
    resultInput.value = resultInput.value.slice(0, -1);
}

async function calculateResult() {
    const expression = resultInput.value;

    try {
        const response = await fetch('/calculate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ expression }),
        });

        const data = await response.json();

        if (response.ok) {
            resultInput.value = data.result;
        } else {
            resultInput.value = `Error: ${data.error}`;
        }
    } catch (error) {
        resultInput.value = 'Error: Could not connect to server';
    }
}
