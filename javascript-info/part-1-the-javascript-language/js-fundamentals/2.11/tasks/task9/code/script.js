let user = prompt("who are you: ", "");

if (user === "Admin") {
  let password = prompt("Hello Admin, please enter password: ")

  if (password === "TheMaster") {
    alert("Welcome!");
  }
  else if (password === "" || password === null) {
    alert("Canceled");
  }
  else {
    alert("Wrong password");
  }
}
else if (user === "" || user === null) {
  alert("Canceled");
}
else {
  alert("I don’t know you");
}
