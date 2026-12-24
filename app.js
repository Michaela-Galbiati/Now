"use strict";

const canvas = document.querySelector("#canvas");
const buttons = [...document.querySelectorAll("[data-palette].swatch")];
const toggle = document.querySelector("#toggle");
const status = document.querySelector("#status");
const reduced = window.matchMedia("(prefers-reduced-motion: reduce)");
let playing = false;
let palette = "Solar";

function update() {
  if (reduced.matches) playing = false;
  canvas.classList.toggle("playing", playing);
  toggle.disabled = reduced.matches;
  toggle.setAttribute("aria-pressed", String(playing));
  toggle.textContent = reduced.matches ? "Movimento reduzido" : playing ? "Pausar movimento" : "Iniciar movimento";
  status.textContent = `Paleta ${palette}. ${reduced.matches
    ? "Movimento desativado pela preferência de movimento reduzido."
    : playing ? "Movimento ativo." : "Movimento pausado."}`;
}
buttons.forEach((button) => {
  button.addEventListener("click", () => {
    canvas.dataset.palette = button.dataset.palette;
    palette = button.textContent;
    buttons.forEach((item) => item.setAttribute("aria-pressed", String(item === button)));
    update();
  });
});
toggle.addEventListener("click", () => {
  playing = !playing;
  update();
});
reduced.addEventListener("change", update);
document.querySelector("#controls").hidden = false;
update();
