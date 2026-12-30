while (true) {
  let userNum = prompt("Enter a number greater than 100: ", "");
  if (userNum > 100) {
    alert(`Nice, your number ${userNum} is larger than 100`);
    break;
  }
  else if (userNum === "") {
    alert("exit");
    break;
  }
  else {
    alert("Please enter a number greater than 100");
  }
}
