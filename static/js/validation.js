function validateLogin() {
    let valid = true;

    let email = document.getElementById("email").value;
    let password = document.getElementById("password").value;

    document.getElementById("emailError").innerText = "";
    document.getElementById("passwordError").innerText = "";

    if (email === "") {
        document.getElementById("emailError").innerText = "Email required";
        valid = false;
    }

    if (password === "") {
        document.getElementById("passwordError").innerText = "Password required";
        valid = false;
    }

    return valid;
}