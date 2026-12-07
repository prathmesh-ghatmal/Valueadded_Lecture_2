async function add(){
    num1=Number(document.getElementById("num1").value);
    num2=Number(document.getElementById("num2").value);
    const response=await fetch("http://127.0.0.1:8000/add",{
        method:"POST",
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify({
            num1:num1,
            num2:num2
        })
    });
    const data=await response.json();
    document.getElementById("result").innerText = "Result: " + data.result;
}
async function sub() {
    num1=Number(document.getElementById("num1").value);
    num2=Number(document.getElementById("num2").value);
    const response=await fetch("http://127.0.0.1:8000/sub",{
        method:"POST",
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify({
            num1:num1,
            num2:num2
        })
    });
    const data=await response.json();
    document.getElementById("result").innerText = "Result: " + data.result;
    
}
async function mul() {
    num1=Number(document.getElementById("num1").value);
    num2=Number(document.getElementById("num2").value);
    const response=await fetch("http://127.0.0.1:8000/mul",{
        method:"POST",
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify({
            num1:num1,
            num2:num2
        })
    });
    const data=await response.json();
    document.getElementById("result").innerText = "Result: " + data.result;
}

async function div() {
    let num1 = Number(document.getElementById("num1").value);
    let num2 = Number(document.getElementById("num2").value);

    try {
        const response = await fetch("http://127.0.0.1:8000/div", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                num1: num1,
                num2: num2
            })
        });

        const data = await response.json();

        if (data.error) {
            document.getElementById("result").innerText =
                "Error: " + data.error;
        }
        else {
            document.getElementById("result").innerText =
                "Result: " + data.result;
        }

    }
    catch (error) {
        document.getElementById("result").innerText =
            "Error: " + error.message;
    }
}
