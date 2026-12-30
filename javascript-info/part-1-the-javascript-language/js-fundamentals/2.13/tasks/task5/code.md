# 5. Replace "for" with "while"

Rewrite the code changing the `for` loop to `while` without altering its behavior (the output should stay same).

```js
for (let i = 0; i < 3; i++) {
  alert( `number ${i}!` );
}
```

---

```js
let i = 0;
while (i < 3) {
  alert(`number ${i}!`);
  i++;
}
```
