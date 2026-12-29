# 2. The name of JavaScript

Using the `if..else` construct, write the code which asks: ‘What is the “official” name of JavaScript?’

If the visitor enters “ECMAScript”, then output “Right!”, otherwise – output: “You don’t know? ECMAScript!”

![image1](assets/image1.png)

---

```js
let name = prompt('What is the "official" name of JavaScript?', "");

if (name == "ECMAScript") {
  alert("Right!");
} else {
  alert("You don’t know? ECMAScript!");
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
