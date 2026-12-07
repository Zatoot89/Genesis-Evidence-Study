(function (scope) {
  "use strict";
  const duration = 30000;
  const travel = 2900;
  const pattern = [1, 0, 2, 1, 2, 0, 0, 1, 2, 1, 0, 2, 1, 0, 2, 1, 2];
  const obstacles = Object.freeze(pattern.map((lane, i) => Object.freeze({lane, hit: 3200 + i * 1550})));
  const fresh = () => ({status: "ready", time: 0, lane: 1, cleared: 0});
  const start = () => ({...fresh(), status: "running"});
  function move(state, direction) {
    if (state.status === "running") state.lane = Math.max(0, Math.min(2, state.lane + Math.sign(direction)));
  }
  function advance(state, dt) {
    if (state.status !== "running" || !Number.isFinite(dt) || dt <= 0) return;
    const end = Math.min(duration, state.time + dt);
    const collision = obstacles.find(o => o.lane === state.lane && end >= o.hit - 180 && state.time < o.hit + 180);
    if (collision) {
      state.time = Math.max(state.time, collision.hit - 180);
      state.status = "collision";
    } else {
      state.time = end;
      if (end === duration) state.status = "finished";
    }
    state.cleared = obstacles.filter(o => state.time >= o.hit + 180).length;
  }
  const api = {duration, travel, obstacles, fresh, start, move, advance};
  if (typeof module !== "undefined") module.exports = api;
  else scope.GenesisRunner = api;
})(globalThis);
