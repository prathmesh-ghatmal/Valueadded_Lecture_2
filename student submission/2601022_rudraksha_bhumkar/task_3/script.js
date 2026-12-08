async function demo_add(){
    num1 = Number(document.getElementById("num1").value);
    num2 = Number(document.getElementById("num2").value);
    const response = await fetch("http://127.0.0.1:8000/add",{
        method: "POST",
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify({
            num1:num1,
            num2:num2
        })
    });
    
    const data = await response.json();
    console.log(data.result)
}

async function demo_sub(){
    num1 = Number(document.getElementById("num1").value);
    num2 = Number(document.getElementById("num2").value);
    const response = await fetch("http://127.0.0.1:8000/sub",{
        method: "POST",
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify({
            num1:num1,
            num2:num2
        })
    });
    
    const data = await response.json();
    console.log(data.result)
}

async function demo_mul(){
    num1 = Number(document.getElementById("num1").value);
    num2 = Number(document.getElementById("num2").value);
    const response = await fetch("http://127.0.0.1:8000/mul",{
        method: "POST",
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify({
            num1:num1,
            num2:num2
        })
    });
    
    const data = await response.json();
    console.log(data.result)
}

async function demo_div(){
    num1 = Number(document.getElementById("num1").value);
    num2 = Number(document.getElementById("num2").value);
    const response = await fetch("http://127.0.0.1:8000/div",{
        method: "POST",
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify({
            num1:num1,
            num2:num2
        })
    });
    
    const data = await response.json();
    console.log(data.result)
}


