// Card drawings: the brand scenes, plus one local drawing for the coming Frames app.
// Flat fills, 3px navy outline, no gradients.
import { SCENES } from './brand.js';
const N = '#22375C', P = '#FFFBF3', M = '#7BB526', K = '#AECBEA';
const st = `stroke="${N}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"`;

export const ART = {
  ...SCENES,

  // A-frame with pinned members
  frame: `<svg viewBox="0 0 320 158" aria-hidden="true">
    <path d="M110 136L160 30 210 136" fill="none" ${st} stroke-width="8"/><path d="M110 136L160 30 210 136" fill="none" stroke="${M}" stroke-width="3" stroke-linecap="round"/>
    <path d="M130 94H190" ${st} stroke-width="8"/><path d="M130 94H190" stroke="${K}" stroke-width="3" stroke-linecap="round"/>
    <g fill="${P}" ${st}><circle cx="160" cy="30" r="7"/><circle cx="130" cy="94" r="6"/><circle cx="190" cy="94" r="6"/></g>
    <path d="M110 136l-14 16h28zM210 136l-14 16h28z" fill="${P}" ${st}/>
    <path d="M240 50v34" ${st}/><path d="M232 76l8 10 8-10" ${st} fill="none"/>
  </svg>`,
};

// Stage -> brand icon name
export const STAGE_ICON = { prep: 'plant', sec: 'lamp', bacc: 'rocket', uni: 'crane' };

// Khamseena tea glass (fluted bottom, reddish tea, mint sprig)
export const GLASS = `<svg class="khamseena__glass" viewBox="0 0 64 80" aria-hidden="true">
  <path d="M10 14h44l-5 58a6 6 0 0 1-6 5H21a6 6 0 0 1-6-5z" fill="#FFFBF3" stroke="#13213A" stroke-width="3" stroke-linejoin="round"/>
  <path d="M13 32h38l-3.6 39a4 4 0 0 1-4 3.6H20.6a4 4 0 0 1-4-3.6z" fill="#9C3A1C"/>
  <path d="M19 58l2 16M27 58l1 17M37 58l-1 17M45 58l-2 16" stroke="#FFFBF3" stroke-width="2" opacity=".55"/>
  <path d="M40 14c4-10 12-12 16-8-2 6-8 9-16 8z" fill="#7BB526" stroke="#13213A" stroke-width="2.5" stroke-linejoin="round"/>
  <path d="M26 8c-2-3 2-5 0-8M34 9c-2-3 2-5 0-8" stroke="#AECBEA" stroke-width="2.4" stroke-linecap="round" fill="none"/>
</svg>`;
