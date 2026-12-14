console.log("Connected to JS")
let a=10;
console.log(typeof(a))
a="abc";
console.log(typeof(a))
a=true;
console.log(typeof(a))
let b;
console.log(typeof(b))

// OBJECT (Non-primitive)
// let person={}  -> Syntax for creating an object

let person={
    name:"John",
    age:30,
    gender:"Male",
    id:1234,
    isadult:true,
}
console.log(typeof(person))
let car={
    color:"Black",
    model:"BMW M4",
    brand:"BMW",
    isSports:true,
    price:50000,
}
console.log(typeof(car))

//function 

function greet() {                   //---> function define
    console.log("Hello, World!");
}
greet();                             //---> function call

for(let i=0;i<5;i++){                //---> for loop
    console.log(i)                   //---> print 0 to 4
}

let add=(a,b)=>                      // Arrow Function
    {
        let c=a+b;
        return c;                    //---> Arrow function define
    }   

console.log(add(5,10))               //---> Arrow function call

let product=(a,b)=>a*b;              //---> Arrow function define

console.log(product(5,10))           //---> Arrow function call

let str="this is a string";
console.log(str.split(" "));
console.log(str.split(" ").reverse().join(" "));

let str1="this is a string";
arr=str1.split(" ");
for (let i = 0; i < arr.length; i++) {
    console.log(arr[i].split("").reverse().join(""));
}

function greet(name, callback) {
    callback(name);
}
function display(name) {
    console.log("Hello, " + name);
}
greet("Alice", display);