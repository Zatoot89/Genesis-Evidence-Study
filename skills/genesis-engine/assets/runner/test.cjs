"use strict";
const assert = require("node:assert/strict");
const E = require("./engine.js");
assert.equal(E.fresh().status, "ready");
let s = E.start();
E.advance(s, 50000);
assert.equal(s.status, "collision");
assert.equal(s.time, E.obstacles[0].hit - 180);
s = E.start();
E.move(s, -1); E.move(s, -1);
assert.equal(s.lane, 0);
E.move(s, 1); E.move(s, 1); E.move(s, 1);
assert.equal(s.lane, 2);
function play(step) {
  const s = E.start();
  while (s.status === "running") {
    const next = E.obstacles.find(o => s.time < o.hit + 180);
    if (next && next.lane === s.lane) E.move(s, s.lane === 2 ? -1 : 1);
    E.advance(s, step);
  }
  return s;
}
for (const dt of [8, 16, 33, 66, 150]) {
  const result = play(dt);
  assert.equal(result.status, "finished");
  assert.equal(result.time, 30000);
  assert.equal(result.cleared, E.obstacles.length);
}
console.log("Passed lane bounds, swept collision, restart and 30-second completion across five frame rates.");
