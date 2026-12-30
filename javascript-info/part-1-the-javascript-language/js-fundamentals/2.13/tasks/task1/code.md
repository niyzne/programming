# 1. Last loop value

What is the last value alerted by this code? Why?

```js
let i = 3;

while (i) {
  alert( i-- );
}
```

---

```js
let i = 3;

while (i) {
  alert( i-- );
}

// 3
// 2
// 1 <- last value, bc decreases by one after each round until reaches falsy number (0)
```
