// Vibration: Android über navigator.vibrate; iPhone bis iOS 26.4 über den Tick eines versteckten Schalters.
// Ab iOS 26.5 vibriert Safari nur beim echten Antippen, dafür liegt ein Schalter auf dem Ulti-Knopf (index.html).
import {S} from './save.js';
let lab, last = 0;
export function buzz(p) {
  if (!S.vib || performance.now() - last < 120) return; last = performance.now();
  if (navigator.vibrate) return void navigator.vibrate(p);
  if (!lab) { lab = document.createElement('label'); lab.hidden = true; lab.innerHTML = '<input type="checkbox" switch>'; document.body.append(lab) } lab.click();
}
