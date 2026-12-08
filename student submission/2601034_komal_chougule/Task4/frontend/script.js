async function add(){
    num1 = Number(document.getElementById("num1").value);
    num2 = Number(document.getElementById("num2").value);
    const response = await fetch("http://127.0.0.1:8000/add",{
        method : "POST",
        headers :{
            "Content-type" : "application/json"
        },
        body : JSON.stringify({
            num1 : num1,
            num2 : num2
        })
    });
    const data = await response.json();
    document.getElementById("display").innerHTML = data.result;
    
}
async function sub(){
    num1 = Number(document.getElementById("num1").value);
    num2 = Number(document.getElementById("num2").value);
    const response = await fetch("http://127.0.0.1:8000/sub",{
        method : "POST",
        headers :{
            "Content-type" : "application/json"
        },
        body : JSON.stringify({
            num1 : num1,
            num2 : num2
        })
    });
    const data = await response.json();
    document.getElementById("display").innerHTML = data.result;
    
}
async function mul(){
    num1 = Number(document.getElementById("num1").value);
    num2 = Number(document.getElementById("num2").value);
    const response = await fetch("http://127.0.0.1:8000/mul",{
        method : "POST",
        headers :{
            "Content-type" : "application/json"
        },
        body : JSON.stringify({
            num1 : num1,
            num2 : num2
        })
    });
    const data = await response.json();
    document.getElementById("display").innerHTML = data.result;
    
}
async function div(){
    num1 = Number(document.getElementById("num1").value);
    num2 = Number(document.getElementById("num2").value);
    const response = await fetch("http://127.0.0.1:8000/div",{
        method : "POST",
        headers :{
            "Content-type" : "application/json"
        },
        body : JSON.stringify({
            num1 : num1,
            num2 : num2
        })
    });
    const data = await response.json();
    document.getElementById("display").innerHTML = data.result;
    
}
async function mod(){
    num1 = Number(document.getElementById("num1").value);
    num2 = Number(document.getElementById("num2").value);
    const response = await fetch("http://127.0.0.1:8000/mod",{
        method : "POST",
        headers :{
            "Content-type" : "application/json"
        },
        body : JSON.stringify({
            num1 : num1,
            num2 : num2
        })
    });
    const data = await response.json();
    document.getElementById("display").innerHTML = data.result;
    
}
async function fdiv(){
    num1 = Number(document.getElementById("num1").value);
    num2 = Number(document.getElementById("num2").value);
    const response = await fetch("http://127.0.0.1:8000/fdiv",{
        method : "POST",
        headers :{
            "Content-type" : "application/json"
        },
        body : JSON.stringify({
            num1 : num1,
            num2 : num2
        })
    });
    const data = await response.json();
    document.getElementById("display").innerHTML = data.result;
    
}
async function pow(){
    num1 = Number(document.getElementById("num1").value);
    num2 = Number(document.getElementById("num2").value);
    const response = await fetch("http://127.0.0.1:8000/pow",{
        method : "POST",
        headers :{
            "Content-type" : "application/json"
        },
        body : JSON.stringify({
            num1 : num1,
            num2 : num2
        })
    });
    const data = await response.json();
    document.getElementById("display").innerHTML = data.result;
    
}
async function equal(){
    num1 = Number(document.getElementById("num1").value);
    num2 = Number(document.getElementById("num2").value);
    const response = await fetch("http://127.0.0.1:8000/equal",{
        method : "POST",
        headers :{
            "Content-type" : "application/json"
        },
        body : JSON.stringify({
            num1 : num1,
            num2 : num2
        })
    });
    const data = await response.json();
    document.getElementById("display").innerHTML = data.result;
    
}