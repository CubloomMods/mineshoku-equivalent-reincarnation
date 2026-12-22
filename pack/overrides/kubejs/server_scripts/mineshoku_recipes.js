// Mineshoku: Equivalent Reincarnation - recipe adjustments (economy safety).
// Each removal closes an EMC arbitrage loop found by ProjectE's exploit logger (see docs/EMC_BALANCING.md).
// The seven loops that existed before were all in Mekanism and Applied Energistics 2, which are no longer in the pack.
ServerEvents.recipes(event => {
  const remove = [
    // add 'mod:recipe_id' entries here when the exploit logger finds a new loop
  ];
  remove.forEach(id => event.remove({ id: id }));
});
