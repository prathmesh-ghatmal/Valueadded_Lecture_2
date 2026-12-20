async function calculate(operation) {
    const num1 = Number(document.getElementById("num1").value);
    const num2 = Number(document.getElementById("num2").value);
    const display = document.getElementById("display");

    if (
        document.getElementById("num1").value.trim() === "" ||
        document.getElementById("num2").value.trim() === ""
    ) {
        display.textContent = "Please enter both numbers.";
        return;
    }

    try {//& "$env:LOCALAPPDATA\Python\pythoncore-3.14-64\python.exe" -m uvicorn main:app --reload
        const response = await fetch(
            `http://127.0.0.1:8000/${operation}`,
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ num1, num2 })
            }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Something went wrong");
        }

        display.textContent = `Result: ${data.result}`;

    } catch (error) {
        display.textContent = `Error: ${error.message}`;
    }
}

function add() { calculate("add"); }
function sub() { calculate("sub"); }
function mul() { calculate("mul"); }
function div() { calculate("div"); }
function mod() { calculate("mod"); }
function fdiv() { calculate("fdiv"); }
function pow() { calculate("pow"); }
function equal() { calculate("equal"); }