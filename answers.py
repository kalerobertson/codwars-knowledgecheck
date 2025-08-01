#1 Solution. Even or Odd

function evenOrOdd(number) {
  return number % 2 === 0 ? "Even" : "Odd";
}

#2 Solution. Convert Number to String

function numberToString(num) {
  // Return a string of the number here!
  return num.toString();
}

const assert = require('chai').assert;

describe("Tests", () => {
  it("test", () => {
    assert.strictEqual(numberToString(67), '67');
    assert.strictEqual(numberToString(0), '0');
    assert.strictEqual(numberToString(-100), '-100');
    
  });
});

#3 Solution. Remove String Spaces 

function noSpace(x){
  return x.replace(/\s/g, '');

}