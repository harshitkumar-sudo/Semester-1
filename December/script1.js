
function calculate(a, b, callback) {
    callback(a,b);
}

function subtraction(a, b) {
    console.log("The difference of " + a + " and " + b + " is: " + (a - b));
}

calculate(10, 5, (a, b) => console.log("The sum of " + a + " and " + b + " is: " + (a + b)));
calculate(10, 5, subtraction);
calculate(10, 5, (a, b) => console.log("The product of " + a + " and " + b + " is: " + (a * b)));


// Q2

function processNumber(n,callback) {
    callback(n);
}

processNumber(5, (n) => console.log("The square of " + n + " is: " + (n * n)));

// Q3

function calculation(a, callback) {
    callback(a);
}

calculation(10, (a) => {
    if (a % 2 === 0) {
        console.log(a + " is even.");
    }  else {
        console.log(a + " is odd.");
    }
});

//using ternary operator
calculation(7, (a) => {
    console.log(a + " is " + (a % 2 === 0 ? "even." : "odd."));
});