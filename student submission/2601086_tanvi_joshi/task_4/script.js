async function demo(){
    num1=Number(document.getElementById("num1").value);
    num2=Number(document.getElementById("num2").value);
    const response=await fetch ("http://127.0.0.1:8000/addition",
        {
            method:"POST",
            headers:{
                "content-Type":"application/jason"
            },

            body: JSON.stringify({
            num1: num1,
            num2: num2
        })
    });
    const data = await response.json();

    document.getElementById("result").innerText =
        data.result ?? data.error;
}
async function demo2(){
    num1=Number(document.getElementById("num1").value);
    num2=Number(document.getElementById("num2").value);
    const response=await fetch ("http://127.0.0.1:8000/subtraction",
        {
            method:"POST",
            headers:{
                "content-Type":"application/jason"
            },
            body: JSON.stringify({
                num1:num1,
                num2:num2
            })
        }
    );
    const data = await response.json();

    document.getElementById("result").innerText =
        data.result ?? data.error;
}
async function demo3(){
    num1=Number(document.getElementById("num1").value);
    num2=Number(document.getElementById("num2").value);
    const response=await fetch("http://127.0.0.1:8000/multiplication",
        {
            method:"POST",
            headers:{
                "content-Type":"application/jason"
            },
            body: JASON.stringify({
                num1:num1,
                num2:num2
            })
        }
    );
    const data = await response.json();

    document.getElementById("result").innerText =
        data.result ?? data.error;
}
async function demo4(){
    num1=Number(document.getElementById("num1").value);
    num2=Number(document.getElementById("num2").value);
    const response=await fetch("http://127.0.0.1:8000/division",
        {
            method:"POST",
            headers:{
                "content-Type":"application/jason"
            },
            body: JASON.stringifly({
                num1:num1,
                num2:num2
            })
        }
    );
    const data = await response.json();

    document.getElementById("result").innerText =
        data.result ?? data.error;
}
