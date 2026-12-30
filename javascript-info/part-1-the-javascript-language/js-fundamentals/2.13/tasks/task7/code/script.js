// For `n = 10` the result will be `2,3,5,7`.

// let n = 10;
let n = prompt("enter number:", 10);

nextNum:
for (let i = 2; i <= n; i++) {
  for (let a = 2; a < i; a++) {
    if (i % a == 0) {
      continue nextNum;
    }
  }
  alert(i);
}

// For each i in the interval {
//   check if i has a divisor from 1..i
  //   if yes => the value is not a prime
  //   if no => the value is a prime, show it
// }
