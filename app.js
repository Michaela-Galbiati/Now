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


// The catalog filters use only local content and no persistent user profile.
const search=document.querySelector("#project-search"),projectCategory=document.querySelector("#project-category");
if(search&&projectCategory){
 const cards=[...document.querySelectorAll("[data-project]")],counter=document.querySelector("#project-count"),empty=document.querySelector("#project-empty");
 const normalized=value=>value.normalize("NFD").replace(/\p{Diacritic}/gu,"").toLowerCase().trim();
 const render=()=>{let count=0;const words=normalized(search.value).split(/\s+/).filter(Boolean);
  cards.forEach(card=>{const matches=(projectCategory.value==="all"||projectCategory.value===card.dataset.category)&&words.every(word=>normalized(card.dataset.search).includes(word));card.hidden=!matches;if(matches)count++});
  counter.textContent=count===1?"1 projeto encontrado":count+" projetos encontrados";empty.hidden=count!==0;
 };
 search.addEventListener("input",render);projectCategory.addEventListener("change",render);
 document.querySelector("#clear-filters").addEventListener("click",()=>{search.value="";projectCategory.value="all";render();search.focus()});
 document.querySelector(".catalog-tools").hidden=false;render();
}

// Color study: a real relative-luminance calculation for the selected colors.
const bgSelect=document.querySelector("#contrast-bg"),fgSelect=document.querySelector("#contrast-fg");
if(bgSelect&&fgSelect){
 const preview=document.querySelector("#contrast-preview"),status=document.querySelector("#contrast-status");
 const luminance=hex=>{const [r,g,b]=hex.slice(1).match(/../g).map(x=>parseInt(x,16)/255).map(c=>c<=.04045?c/12.92:Math.pow((c+.055)/1.055,2.4));return .2126*r+.7152*g+.0722*b;};
 const update=()=>{preview.style.background=bgSelect.value;preview.style.color=fgSelect.value;const a=luminance(bgSelect.value),b=luminance(fgSelect.value);status.textContent="Contraste: "+((Math.max(a,b)+.05)/(Math.min(a,b)+.05)).toFixed(2).replace(".",",")+":1";};
 bgSelect.addEventListener("change",update);fgSelect.addEventListener("change",update);
 document.querySelector("#contrast-controls").hidden=false;update();
}

const formPreview=document.querySelector("#form-preview");
if(formPreview){
 const buttons=[...document.querySelectorAll("[data-composition]")];
 const names={balanced:"equilíbrio",diagonal:"diagonal",centered:"central"};
 buttons.forEach(button=>button.addEventListener("click",()=>{formPreview.dataset.layout=button.dataset.composition;buttons.forEach(b=>b.setAttribute("aria-pressed",String(b===button)));document.querySelector("#form-status").textContent="Composição "+names[button.dataset.composition]+".";}));
 document.querySelector("#form-controls").hidden=false;
}

const movement=document.querySelector("#motion-experiment");
if(movement){
 const toggle=document.querySelector("#concept-motion-toggle"),status=document.querySelector("#movement-status");
 const reduced=matchMedia("(prefers-reduced-motion: reduce)");let playing=false;
 const render=()=>{if(reduced.matches)playing=false;movement.classList.toggle("active",playing);toggle.disabled=reduced.matches;toggle.setAttribute("aria-pressed",String(playing));toggle.textContent=reduced.matches?"Movimento reduzido":playing?"Pausar sequência":"Iniciar sequência";status.textContent=reduced.matches?"Sequência desativada pela preferência de movimento reduzido.":playing?"Sequência ativa.":"Sequência pausada.";};
 toggle.addEventListener("click",()=>{playing=!playing;render()});reduced.addEventListener("change",render);toggle.hidden=false;render();
}

// Artwork can be viewed at a larger size without leaving the case study.
const modal=document.querySelector("#art-modal"),modalContent=document.querySelector("#art-modal-content"),modalClose=document.querySelector(".art-close");
let modalTrigger=null,priorBodyOverflow="";
document.querySelectorAll(".zoom-art").forEach(button=>{
 button.hidden=false;
 button.addEventListener("click",()=>{
  const figure=button.closest("figure"),visual=figure.querySelector(".visual");
  modalTrigger=button;priorBodyOverflow=document.body.style.overflow;
  const clone=visual.cloneNode(true);modalContent.replaceChildren(clone);
  modal.showModal();document.body.style.overflow="hidden";modalClose.focus();
 });
});
modalClose.addEventListener("click",()=>modal.close());
modal.addEventListener("click",event=>{if(event.target===modal){const rect=modal.getBoundingClientRect();if(event.clientX<rect.left||event.clientX>rect.right||event.clientY<rect.top||event.clientY>rect.bottom)modal.close();}});
modal.addEventListener("close",()=>{document.body.style.overflow=priorBodyOverflow;modalContent.replaceChildren();modalTrigger?.focus()});
