# 9. Check the login

Write the code which asks for a login with `prompt`.

If the visitor enters `"Admin"`, then `prompt` for a password, if the input is an empty line or Esc – show “Canceled”, if it’s another string – then show “I don’t know you”.

The password is checked as follows:

- If it equals “TheMaster”, then show “Welcome!”,
- Another string – show “Wrong password”,
- For an empty string or cancelled input, show “Canceled”

The schema:

![image1](assets/image1.png)

Please use nested `if` blocks. Mind the overall readability of the code.

Hint: passing an empty input to a prompt returns an empty string `''`. Pressing ESC during a prompt returns `null`.

---

```js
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
```

```html
<!DOCTYPE HTML>
<html>
<body>
  <script src="script.js"></script>
</body>
</html>
```
