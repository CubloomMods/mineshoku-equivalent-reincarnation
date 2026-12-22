// DEV TEST ONLY (never shipped): reports kit/gamerules then stops the integrated server so the world saves cleanly.
PlayerEvents.loggedIn(event => {
  const p = event.player;
  const server = event.server;
  server.scheduleInTicks(400, () => {
    const counts = {};
    p.inventory.allItems.forEach(s => { if (!s.empty) counts[s.id] = (counts[s.id] || 0) + s.count; });
    console.info('[TEST] inventory=' + JSON.stringify(counts));
    console.info('[TEST] stage_has_kit=' + p.stages.has('mineshoku_starter_kit_v1'));
    server.runCommand('gamerule keepInventory');
    server.runCommand('difficulty');
    server.runCommand('projecte emc get ' + p.username);
    server.scheduleInTicks(40, () => { console.info('[TEST] stopping'); server.runCommand('stop'); });
  });
});
