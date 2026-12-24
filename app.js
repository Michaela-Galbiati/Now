"use strict";

const canvas = document.querySelector("#canvas");
if (canvas) {
  const toggle = document.querySelector("#toggle");
  const status = document.querySelector("#status");
  const sampleStatus = document.querySelector("#sample-status");
  const reduced = window.matchMedia("(prefers-reduced-motion: reduce)");
  const labels = {
    palette: {solar: "Solar", violet: "Violeta", ocean: "Oceano"},
    layout: {balanced: "Equilíbrio", diagonal: "Diagonal", centered: "Central"},
    speed: {slow: "Lenta", normal: "Média", fast: "Rápida"},
  };
  const standard = {palette:"solar", layout:"balanced", speed:"normal"};
  let state = {...standard};
  let playing = false;
  const samples = {a:null, b:null};

  const describe = (settings) => `Paleta ${labels.palette[settings.palette]} · Composição ${labels.layout[settings.layout]} · Velocidade ${labels.speed[settings.speed]}`;

  function update() {
    if (reduced.matches) playing = false;
    Object.keys(labels).forEach(key => {
      canvas.dataset[key] = state[key];
      document.querySelectorAll(`button[data-${key}]`).forEach(button => {
        button.setAttribute("aria-pressed", String(button.dataset[key] === state[key]));
      });
    });
    canvas.classList.toggle("playing", playing);
    toggle.disabled = reduced.matches;
    toggle.setAttribute("aria-pressed", String(playing));
    toggle.textContent = reduced.matches ? "Movimento reduzido" : playing ? "Pausar movimento" : "Iniciar movimento";
    status.textContent = `${describe(state)}. ${reduced.matches
      ? "Movimento desativado pela preferência de movimento reduzido."
      : playing ? "Movimento ativo." : "Movimento pausado."}`;
  }
  Object.keys(labels).forEach(key => {
    document.querySelectorAll(`button[data-${key}]`).forEach(button => {
      button.addEventListener("click", () => {
        state[key] = button.dataset[key];
        update();
      });
    });
  });
  toggle.addEventListener("click", () => {
    playing = !playing;
    update();
  });
  document.querySelector("#reset").addEventListener("click", () => {
    state = {...standard};
    playing = false;
    update();
  });
  reduced.addEventListener("change", update);

  function renderSample(slot) {
    const settings = samples[slot];
    const preview = document.querySelector(`#sample-${slot}-preview`);
    const description = document.querySelector(`#sample-${slot}-description`);
    document.querySelector(`[data-restore="${slot}"]`).disabled = !settings;
    preview.hidden = !settings;
    description.textContent = settings ? describe(settings) : "Nenhuma amostra salva.";
    if (settings) Object.keys(settings).forEach(key => {preview.dataset[key] = settings[key];});
  }
  for (const slot of ["a","b"]) {
    document.querySelector(`[data-save="${slot}"]`).addEventListener("click", () => {
      samples[slot] = {...state};
      renderSample(slot);
      sampleStatus.textContent = `Amostra ${slot.toUpperCase()} salva. ${describe(state)}.`;
    });
    document.querySelector(`[data-restore="${slot}"]`).addEventListener("click", () => {
      if (!samples[slot]) return;
      state = {...samples[slot]};
      playing = false;
      update();
      sampleStatus.textContent = `Amostra ${slot.toUpperCase()} aplicada. Movimento pausado.`;
    });
  }
  document.querySelector("#clear").addEventListener("click", () => {
    samples.a = samples.b = null;
    renderSample("a");
    renderSample("b");
    sampleStatus.textContent = "Amostras limpas.";
  });
  document.querySelector("#controls").hidden = false;
  document.querySelector("#comparison").hidden = false;
  update();
}
