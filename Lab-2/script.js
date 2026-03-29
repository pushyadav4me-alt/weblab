// 1. var, let, const

var x = 10; // function-scoped
let y = 20; // block-scoped (mutable)
const z = 30; //immutable

console.log(x, y, z);

x = 15;
y = 25;
// z = 35; //not allowed (const)

//2.Function(Traditional)
function sum(a, b) {
  return a + b;
}

console.log("Sum:", sum(5, 3));

// 3.Arrow Function
const sumArrow = (a, b) => {
  return a + b;
};

console.log("Arrow Sum:", sumArrow(10, 5));

// Short arrow function (implicit return)
const multiply = (a, b) => a * b;

console.log("Multiply:", multiply(4, 2));

// 4. Object
let student = {
  name: "Ram",
  age: 20,
  course: "BCT",
};
console.log("Student:", student);
console.log("Name:", student.name);

// 5.Array

let fruits = ["apple", "banana", "orange", "mango"];

console.log("Fruits:", fruits);

// 6. map() - transform array
let upperFruits = fruits.map((fruit) => fruit.toUpperCase());
console.log("Uppercase Fruits:", upperFruits);

// 7. filter() - filter data

let filteredFruits = fruits.filter((fruit) => fruit.length > 5);

console.log("Filtered Fruits:", filteredFruits);

// 8. Spread Operator (...)

let moreFruits = ["grapes", "kiwi"];
let allFruits = [...fruits, ...moreFruits];

console.log("All Fruits:", allFruits);

// Copy array
let copyFruits = [...fruits];
console.log("Copied Array:", copyFruits);

// 9. Function Call Flow (Call Stack Example)
function a() {
  b();
  console.log("A");
}
function b() {
  c();
  console.log("B");
}
function c() {
  console.log(sum(2, 3));
  console.log("C");
}
a();
