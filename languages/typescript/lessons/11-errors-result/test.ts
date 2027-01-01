import { mapResult } from "./exercise";

function expect(actual: unknown, expected: unknown): void {
  if (JSON.stringify(actual) !== JSON.stringify(expected)) {
    throw new Error("Expected " + JSON.stringify(expected) + ", got " + JSON.stringify(actual));
  }
}

expect(mapResult({ok:true,value:0}, n => n+1), {ok:true,value:1});
expect(mapResult({ok:false,error:"bad"}, () => { throw Error(); }), {ok:false,error:"bad"});
console.log("PASS");
