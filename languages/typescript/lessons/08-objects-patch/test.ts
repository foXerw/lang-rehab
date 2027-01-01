import { update } from "./exercise";

function expect(actual: unknown, expected: unknown): void {
  if (JSON.stringify(actual) !== JSON.stringify(expected)) {
    throw new Error("Expected " + JSON.stringify(expected) + ", got " + JSON.stringify(actual));
  }
}

expect(update(Object.freeze({port:80,tls:true}),{tls:false}), {port:80,tls:false});
expect(update({port:20,tls:false},{port:0}), {port:0,tls:false});
expect(update({port:1,tls:true},{}), {port:1,tls:true});
console.log("PASS");
