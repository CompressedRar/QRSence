function handleFileSelect(evt) { 
    var files = evt.target.files; 
    var f = files[0]; 
    var reader = new FileReader();
    reader.onload = (
        function(theFile) { 
            return function(e) { 
                document.getElementById("upload-button").style.backgroundImage = `url(${e.target.result})`;
                document.getElementById("upload-button").textContent = "";
            }; 
        }
    )(f);
    reader.readAsDataURL(f); 
}

var file = document.getElementById("upload");
var id_input = document.getElementById("id-number");
var reg_form = document.getElementById("register-form");
file.addEventListener('change', handleFileSelect, false);


var newpass = reg_form.password;
var confirmpass = reg_form.confirmpassword;


var verificationCode = String(Math.floor(Math.random()*100000000));
var submits = document.getElementById("subs");
var verifyContainer = document.getElementById("verify-container");
var verifyCode = document.getElementById("code-textbox");
var verifyButton = document.getElementById("verify-button");
var emailNiya = document.getElementById("emailniya");



verifyButton.addEventListener("click", ()=>{

    loading(verifyButton);

    setTimeout(()=>{
        if(String(verifyCode.value).trim() == verificationCode){
            verifyContainer.style.display = "none";
       }
       else {
            var newWarning = document.createElement("p");
            newWarning.setAttribute("class", "register");
            newWarning.textContent = "Incorrect verification code.";
            document.body.append(newWarning);
       } 
       verifyButton.textContent = "Verify";
    }, 2000);

});

function validateMuna(){
    var areAllInputsFilled = false;     
    submits.value = "Processing..."
    
    for(i of document.querySelectorAll('input')){
        console.log(document.querySelectorAll('input'));
        console.log(i.value.length == 0);
        if (i.value.length == 0){
            areAllInputsFilled = false;
            break;
        }
        else {
            areAllInputsFilled = true;
        }
    }
    if (!areAllInputsFilled){
        var newWarning = document.createElement("p");
        newWarning.setAttribute("class", "register");
        newWarning.textContent = "Please fill all of the inputs.";
        document.body.append(newWarning);
        submits.value = "Create Account";
        return false;
    }

    if(newpass.value.length <= 7){
        var newWarning = document.createElement("p");
        newWarning.setAttribute("class", "register");
        newWarning.textContent = "The password must have at least 8 characters or more.";
        document.body.append(newWarning);
        submits.value = "Create Account";
        return false;
    }
    
    if(newpass.value != confirmpass.value){
        var newWarning = document.createElement("p");
        newWarning.setAttribute("class", "register");
        newWarning.textContent = "The passwords are not equal.";
        document.body.append(newWarning);
        submits.value = "Create Account";
        return false;
    }

    if(verifyContainer.style.display == ""){
        
        fetch(`http://127.0.0.1:5000/verification-code/?email=${emailNiya.value}&code=${verificationCode}`).then(x=>x.json()).then(res =>{
            verifyContainer.style.display = "flex";
            submits.value = "Create Account";
        });
        return false;
    }


    reg_form.submit();
}

subs.addEventListener("click", ()=>{
    

});

function loading(element){
    for(const i of element.children){
        i.style.display = "none";
    }
    element.innerHTML +=`<span class="material-symbols-outlined loadingicon" >autorenew</span>`;
}
